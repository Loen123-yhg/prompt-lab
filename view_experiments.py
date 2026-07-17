import json
from pathlib import Path


def shorten_text(text, max_length=80):
    if len(text) <= max_length:
        return text

    return text[:max_length] + "..."


def load_experiments(file_path="experiments.jsonl"):
    path = Path(file_path)

    if not path.exists():
        return []

    experiments = []

    with path.open("r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            try:
                experiment = json.loads(line)
            except json.JSONDecodeError:
                print(f"Skip invalid line: {line}")
                continue

            experiments.append(experiment)

    return experiments


def print_experiment_summary(experiment, index):
    print(f"\n[{index}] {experiment.get('created_at', 'unknown time')}")
    print(f"Model: {experiment.get('model', 'unknown model')}")
    print(f"Temperature: {experiment.get('temperature', 'unknown')}")
    print(f"Top_p: {experiment.get('top_p', 'unknown')}")
    print(f"Max output tokens: {experiment.get('max_output_tokens', 'unknown')}")
    print(f"User prompt: {shorten_text(experiment.get('user_prompt', ''))}")
    print(f"Answer: {shorten_text(experiment.get('answer', ''))}")


def main():
    experiments = load_experiments()

    if not experiments:
        print("No experiments found. Run prompt_lab.py first.")
        return

    print(f"Found {len(experiments)} experiment(s).")

    for index, experiment in enumerate(experiments, start=1):
        print_experiment_summary(experiment, index)


if __name__ == "__main__":
    main()
