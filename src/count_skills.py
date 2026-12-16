import pandas as pd
from pathlib import Path
TXT_ROUTE = "data/raw/"
VACANCIES_ROUTE = "data/vacancies.csv"

vacancies_table = pd.read_csv(VACANCIES_ROUTE, index_col='id')

vacancies_text = []

for vacancy_id in vacancies_table.index:
    file_path = f"{TXT_ROUTE}{vacancy_id}.txt"

    with open(file_path, "r", encoding="utf-8") as file:
        #in there we have to have files where first row(0 by index) is filled by a link
        next(file,None)
        text = file.read()
        vacancies_text.append(" ".join(text.splitlines()))

vacancies_table['text'] = vacancies_text

Path("data/processed").mkdir(parents=True, exist_ok=True)
vacancies_table.to_csv("data/processed/vacancies.csv")