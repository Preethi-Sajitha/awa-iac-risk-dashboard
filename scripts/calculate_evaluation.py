from pathlib import Path

import pandas as pd


INPUT_FILE = Path("evaluation/evaluation_results.csv")


def show_result(dataframe, column):
    counts = dataframe[column].value_counts()

    yes_count = int(counts.get("Yes", 0))
    partly_count = int(counts.get("Partly", 0))
    no_count = int(counts.get("No", 0))
    total = len(dataframe)

    yes_percentage = (yes_count / total) * 100

    print(f"\n{column}")
    print(f"Yes: {yes_count}")
    print(f"Partly: {partly_count}")
    print(f"No: {no_count}")
    print(f"Exact agreement: {yes_percentage:.1f}%")


def main():
    if not INPUT_FILE.exists():
        print(f"File not found: {INPUT_FILE}")
        return

    data = pd.read_csv(INPUT_FILE)

    print(f"Test cases evaluated: {len(data)}")

    columns = [
        "detected",
        "correct_file",
        "correct_category",
        "correct_priority",
        "control_mapped",
        "action_provided",
    ]

    for column in columns:
        show_result(data, column)


if __name__ == "__main__":
    main()