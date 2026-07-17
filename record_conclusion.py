from datetime import datetime
from pathlib import Path

from compare_experiments import ask_experiment_number
from view_experiments import load_experiments, print_experiment_summary


def ask_conclusion():
    conclusion = input("\nYour conclusion: ").strip()

    if not conclusion:
        print("Conclusion cannot be empty.")
        return None

    return conclusion


def save_conclusion(first_number, second_number, first_experiment, second_experiment, conclusion):
    file_path = Path("conclusions.md")
    created_at = datetime.now().isoformat(timespec="seconds")

    content = f"""
## Conclusion {created_at}

- Compared experiments: {first_number} and {second_number}
- First temperature: {first_experiment.get("temperature", "unknown")}
- Second temperature: {second_experiment.get("temperature", "unknown")}
- First user prompt: {first_experiment.get("user_prompt", "")}
- Second user prompt: {second_experiment.get("user_prompt", "")}

Conclusion:
{conclusion}
"""

    with file_path.open("a", encoding="utf-8") as file:
        file.write(content)


def main():
    experiments = load_experiments()

    if len(experiments) < 2:
        print("Need at least 2 experiments to write a comparison conclusion.")
        return

    print(f"Found {len(experiments)} experiment(s).")

    for index, experiment in enumerate(experiments, start=1):
        print_experiment_summary(experiment, index)

    first_number = ask_experiment_number("\nFirst experiment number: ", len(experiments))
    if first_number is None:
        return

    second_number = ask_experiment_number("Second experiment number: ", len(experiments))
    if second_number is None:
        return

    if first_number == second_number:
        print("Please choose two different experiments.")
        return

    first_experiment = experiments[first_number - 1]
    second_experiment = experiments[second_number - 1]

    conclusion = ask_conclusion()
    if conclusion is None:
        return

    save_conclusion(
        first_number=first_number,
        second_number=second_number,
        first_experiment=first_experiment,
        second_experiment=second_experiment,
        conclusion=conclusion,
    )

    print("Saved to conclusions.md")


if __name__ == "__main__":
    main()
