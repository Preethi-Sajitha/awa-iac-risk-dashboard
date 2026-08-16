from pathlib import Path

import pandas as pd


FINDINGS_FILE = Path("outputs/processed_findings.csv")
CONTROLS_FILE = Path("data/control_mapping.csv")
OUTPUT_FILE = Path("outputs/dashboard_findings.csv")


SEVERITY_SCORES = {
    "Low": 10,
    "Medium": 25,
    "High": 40,
    "Critical": 55,
}

EXPOSURE_SCORES = {
    "Private": 0,
    "Broad": 10,
    "Public": 20,
}

THREAT_SCORES = {
    "Low": 0,
    "Clear": 5,
    "Multiple": 10,
}


def classify_finding(check_name: str, resource: str):
    text = f"{check_name} {resource}".lower()

    if any(
        word in text
        for word in [
            "public",
            "internet",
            "0.0.0.0/0",
            "publicly accessible",
        ]
    ):
        if "security group" in text or "ingress" in text:
            return (
                "Network exposure",
                "Critical",
                "Public",
                "Multiple",
                "Restrict inbound access to approved IP addresses.",
            )

        return (
            "Data exposure",
            "Critical",
            "Public",
            "Multiple",
            "Remove public access and apply restrictive access settings.",
        )

    if any(
        word in text
        for word in [
            "iam",
            "wildcard",
            "least privilege",
            "policy",
            "permission",
        ]
    ):
        return (
            "Identity and access",
            "High",
            "Broad",
            "Clear",
            "Replace wildcard permissions with required actions and resources.",
        )

    if any(
        word in text
        for word in [
            "encrypt",
            "encryption",
            "unencrypted",
        ]
    ):
        return (
            "Data protection",
            "High",
            "Private",
            "Clear",
            "Enable encryption using an approved AWS encryption option.",
        )

    if any(
        word in text
        for word in [
            "cloudtrail",
            "logging",
            "log file",
            "monitoring",
        ]
    ):
        return (
            "Logging and monitoring",
            "Medium",
            "Private",
            "Clear",
            "Enable logging, validation and monitoring.",
        )

    if any(
        word in text
        for word in [
            "kms",
            "key rotation",
            "rotation",
        ]
    ):
        return (
            "Key management",
            "Medium",
            "Private",
            "Clear",
            "Enable automatic key rotation and review key access.",
        )

    return (
        "Other",
        "Low",
        "Private",
        "Low",
        "Review the Checkov guideline and apply an appropriate control.",
    )


def calculate_score(severity, exposure, threat):
    return min(
        SEVERITY_SCORES.get(severity, 10)
        + EXPOSURE_SCORES.get(exposure, 0)
        + THREAT_SCORES.get(threat, 0),
        100,
    )


def assign_priority(score):
    if score >= 75:
        return "Critical"

    if score >= 50:
        return "High"

    if score >= 25:
        return "Medium"

    return "Low"


def extract_test_case(file_path):
    normalised = str(file_path).replace("\\", "/")

    for part in normalised.split("/"):
        if part.startswith("TC"):
            return part

    return "Unknown"


def main():
    if not FINDINGS_FILE.exists():
        print(f"Missing file: {FINDINGS_FILE}")
        return

    if not CONTROLS_FILE.exists():
        print(f"Missing file: {CONTROLS_FILE}")
        return

    findings = pd.read_csv(FINDINGS_FILE)
    controls = pd.read_csv(CONTROLS_FILE)

    classifications = findings.apply(
        lambda row: classify_finding(
            str(row.get("check_name", "")),
            str(row.get("resource", "")),
        ),
        axis=1,
        result_type="expand",
    )

    classifications.columns = [
        "risk_category",
        "final_severity",
        "exposure_level",
        "threat_relevance",
        "recommended_action",
    ]

    findings = pd.concat([findings, classifications], axis=1)

    findings["vulnerability_intelligence"] = "Not applicable"

    findings["risk_score"] = findings.apply(
        lambda row: calculate_score(
            row["final_severity"],
            row["exposure_level"],
            row["threat_relevance"],
        ),
        axis=1,
    )

    findings["priority"] = findings["risk_score"].apply(assign_priority)

    findings["test_case"] = findings["file_path"].apply(extract_test_case)

    findings = findings.merge(
        controls,
        on="risk_category",
        how="left",
    )

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    findings.to_csv(OUTPUT_FILE, index=False)

    print(f"Dashboard rows created: {len(findings)}")
    print(f"Dashboard data saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()