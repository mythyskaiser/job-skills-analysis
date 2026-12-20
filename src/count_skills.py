import pandas as pd
from pathlib import Path
import re

TXT_ROUTE = "data/raw/"
VACANCIES_RAW_ROUTE = "data/vacancies.csv"
VACANCIES_PROCESSED_ROUTE = "data/processed/vacancies_processed.csv"

def has_skill(text:str, skill:str) -> bool:
    escaped = re.escape(skill) #it does need to words who has special symbols
    pattern = rf"(?<!\w){escaped}(?!\w)"
    return bool(re.search(pattern, text, flags=re.IGNORECASE | re.ASCII))

vacancies_table_raw = pd.read_csv(VACANCIES_RAW_ROUTE, index_col='id')

# Adding text column in the vacancies.csv
vacancies_text = []
for vacancy_id in vacancies_table_raw.index:
    file_path = f"{TXT_ROUTE}{vacancy_id}.txt"

    with open(file_path, "r", encoding="utf-8") as file:
        #in there we have to have files where first row(0 by index) is filled by a link
        next(file,None)
        text = file.read()
        vacancies_text.append(" ".join(text.splitlines()))

vacancies_table_raw['text'] = vacancies_text
Path("data/processed").mkdir(parents=True, exist_ok=True)
vacancies_table_raw.to_csv(VACANCIES_PROCESSED_ROUTE)

## Counting an certain Skills amount
skills = [
    "Python",
    "PyTorch",
    "TensorFlow",
    "Linux",
    "AWS",
    "scikit-learn",
    "SQL",
    "Docker",
    "Git",
    "GCP",
    "Tableau",
    "Power BI",
    "Azure",
    "Excel",
    "BigQuery",
    "Jira",
    "R",
    "Keras",
    "FastAPI",
    "PostgreSQL",
    "Api",
    "MLFlow",
    "Deploy"
]

vacancies_table = pd.read_csv(VACANCIES_PROCESSED_ROUTE, index_col='id')
skills_counted = {}
for vacancy_id in vacancies_table.index:
    vacancy_text = vacancies_table.loc[vacancy_id, 'text'].lower()
    for skill in skills:
        if has_skill(vacancy_text, skill):
            skills_counted[skill] = skills_counted.get(skill, 0) + 1

print(skills_counted)

skills_counted_pandas_col = pd.Series(skills_counted, name = "Count of skills").sort_values(ascending=False)
print(skills_counted_pandas_col)