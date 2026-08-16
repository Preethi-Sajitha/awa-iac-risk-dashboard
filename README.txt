# AWS Infrastructure as Code Risk Dashboard

## Purpose

This project is a local research prototype for analysing deliberately insecure AWS Terraform files. Checkov performs static analysis, Python processes the scan output, and Streamlit presents the findings in a dashboard.

## Safety notice

The Terraform files in this project are deliberately insecure test cases.

Do not deploy them to AWS.

The project uses static analysis only. No AWS account is required and no cloud resources are created.

## Main requirements

- Python
- Checkov
- Pandas
- Plotly
- Streamlit

## Install dependencies

Create a Python virtual environment and run:

python -m pip install -r requirements.txt

## Run the Checkov scan

On Windows:

cmd /c "checkov -d terraform_cases --framework terraform -o json --soft-fail > scan_results\checkov_results.json"

## Process the findings

python scripts\parse_checkov.py

python scripts\prepare_dashboard_data.py

## Run the dashboard

streamlit run app.py

Open:

http://localhost:8501

## Run the evaluation

python scripts\calculate_evaluation.py

## Project outputs

The outputs folder contains the processed Checkov findings and the enriched dashboard dataset.

The evaluation folder contains the scenario evaluation results.

## Important limitation

The dashboard is a research prototype. Risk classification is based on simple rules and should not be treated as formal compliance certification or production security advice.