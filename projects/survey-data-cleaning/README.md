# Automated Survey Data Cleaning and Quality Analysis

A beginner-friendly Python project that generates a **synthetic survey dataset** and demonstrates a repeatable data-cleaning workflow with Pandas and NumPy.

## Problem statement

Raw survey data can contain duplicate records, missing answers, and inconsistent text formatting. These issues can distort summaries and downstream analysis.

## Objectives

- Generate a reproducible survey dataset with 10,000 original responses.
- Explore the dataset and identify data-quality issues.
- Remove duplicate records.
- Replace missing categorical responses with `Unknown` rather than guessing.
- Standardize text values.
- Validate the cleaned output and report before/after metrics.

## Tools

- Python
- Pandas
- NumPy

## Project structure

```text
survey-data-cleaning/
├── create_dataset.py
├── eda.py
├── cleaning.py
├── validation.py
├── project_report.py
├── requirements.txt
└── README.md
```

## Run locally

1. Create and activate a virtual environment (recommended).
2. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Generate the raw dataset:

   ```bash
   python create_dataset.py
   ```

4. Explore the raw data:

   ```bash
   python eda.py
   ```

5. Clean the data:

   ```bash
   python cleaning.py
   ```

6. Validate the output and generate the report:

   ```bash
   python validation.py
   python project_report.py
   ```

The CSV files are generated locally by the scripts and are intentionally excluded from Git.

## Data quality results

| Metric | Raw data | Cleaned data |
|---|---:|---:|
| Rows | 10,100 | 10,000 |
| Duplicate rows | 100 | 0 |
| Missing cells | 6,638 | 0 |

The raw missing-cell count is measured before duplicate removal. After duplicates are removed, 6,575 missing cells remain to be handled.

## Cleaning decisions

- Duplicate rows are removed with `drop_duplicates()`.
- Missing values in Gender, City, and Satisfaction are replaced with `Unknown`.
- Categorical text is trimmed and converted to title case.
- The final dataset is checked for remaining missing values and duplicates.

## Important dataset note

This project uses **synthetically generated data** for learning and demonstration. It does not represent real survey respondents. No real-world processing-time reduction has been measured, so this project does not claim a 30% time saving.

## Author

**Varimadla Rajashekhar**  
B.Tech, Computer Science and Engineering · 2026  
Aspiring Data Analyst
