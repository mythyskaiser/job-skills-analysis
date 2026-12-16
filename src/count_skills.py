import pandas as pd

TXT_ROUTE = "data/raw/"
VACANCIES_ROUTE = "data/vacancies.csv"

vacancies_table = pd.read_csv(VACANCIES_ROUTE, index_col='id')

vacancies_text = []

for vacancy_id in vacancies_table.index:
    file_path = f"{TXT_ROUTE}{vacancy_id}.txt"

    with open(file_path, "r", encoding="utf-8") as file:
        next(file,None)
        text = file.read()
        vacancies_text.append("".join(text.splitlines()))

vacancies_table['text'] = vacancies_text
vacancies_table.to_csv("data/vacancies.csv")