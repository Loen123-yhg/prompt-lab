from view_experiments import load_experiments, print_experiment_summary


def ask_experiment_number(prompt_text, max_number):
    user_input = input(prompt_text).strip()

    try:
        number = int(user_input)
    except ValueError:
        print("Please enter a valid integer.")
        return None

    if number < 1 or number > max_number:
        print(f"Please enter a number between 1 and {max_number}.")
        return None

    return number


def print_comparison(first_experiment, second_experiment):
    print("\n=== Parameter Comparison ===")
    print(f"Model: {first_experiment.get('model', 'unknown')}  |  {second_experiment.get('model', 'unknown')}")
    print(f"Temperature: {first_experiment.get('temperature', 'unknown')}  |  {second_experiment.get('temperature', 'unknown')}")
    print(f"Top_p: {first_experiment.get('top_p', 'unknown')}  |  {second_experiment.get('top_p', 'unknown')}")
    print(
        "Max output tokens: "
        f"{first_experiment.get('max_output_tokens', 'unknown')}  |  "
        f"{second_experiment.get('max_output_tokens', 'unknown')}"
    )

    print("\n=== Prompt Comparison ===")
    print("\nFirst user prompt:")
    print(first_experiment.get("user_prompt", ""))
    print("\nSecond user prompt:")
    print(second_experiment.get("user_prompt", ""))

    print("\n=== Answer Comparison ===")
    print("\nFirst answer:")
    print(first_experiment.get("answer", ""))
    print("\nSecond answer:")
    print(second_experiment.get("answer", ""))


def main():
    experiments = load_experiments()

    if len(experiments) < 2:
        print("Need at least 2 experiments to compare. Run prompt_lab.py first.")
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

    print_comparison(first_experiment, second_experiment)


if __name__ == "__main__":
    main()
