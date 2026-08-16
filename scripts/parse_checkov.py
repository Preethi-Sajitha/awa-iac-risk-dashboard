import json
from pathlib import Path

import pandas as pd


INPUT_FILE = Path("scan_results/checkov_results.json")
OUTPUT_FILE = Path("outputs/processed_findings.csv")


def load_checkov_json(file_path: Path):
    """Read the Checkov JSON file."""
    with file_path.open("r", encoding="utf-8") as file:
        return json.load(file)


def get_reports(data):
    """Return a list so that dictionary and list results both work."""
    if isinstance(data, dict):
        return [data]

    if isinstance(data, list):
        return data

    raise ValueError("Unsupported Checkov JSON structure.")


def extract_failed_checks(data):
    """Extract the important fields from failed Checkov checks."""
    findings = []

    for report in get_reports(data):
        failed_checks = report.get("results", {}).get("failed_checks", [])

        for check in failed_checks:
            line_range = check.get("file_line_range", [])

            findings.append(
                {
                    "check_id": check.get("check_id", "Unknown"),
                    "check_name": check.get("check_name", "Unknown"),
                    "resource": check.get("resource", "Unknown"),
                    "file_path": check.get("file_path", "Unknown"),
                    "line_start": (
                        line_range[0] if len(line_range) > 0 else ""
                    ),
                    "line_end": (
                        line_range[1] if len(line_range) > 1 else ""
                    ),
                    "severity": check.get("severity") or "",
                    "guideline": check.get("guideline") or "",
                }
            )

    return findings


def main():
    if not INPUT_FILE.exists():
        print(f"Input file not found: {INPUT_FILE}")
        return

    data = load_checkov_json(INPUT_FILE)
    findings = extract_failed_checks(data)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    dataframe = pd.DataFrame(findings)
    dataframe.to_csv(OUTPUT_FILE, index=False)

    print(f"Failed checks found: {len(dataframe)}")
    print(f"CSV saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()