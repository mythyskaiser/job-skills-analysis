import pandas as pd

TXT_ROUTE = "data/raw/"
VACANCIES_ROUTE = "data/vacancies.csv"

vacancies_table = pd.read_csv(VACANCIES_ROUTE, index_col='id')

vacancies_text = []

for vacancy_id in vacancies_table.index:
    file_path = f"{TXT_ROUTE}{vacancy_id}.txt"
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            text = file.read()
            vacancies_text.append(text)
    except FileNotFoundError:
        print(f"File not found: {file_path}")

print(vacancies_text)