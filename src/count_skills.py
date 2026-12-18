import pandas as pd
from pathlib import Path
TXT_ROUTE = "data/raw/"
VACANCIES_RAW_ROUTE = "data/vacancies.csv"
VACANCIES_PROCESSED_ROUTE = "data/processed/vacancies_processed.csv"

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
    "python",
    "機械学習",
    "pytorch",
    "生成ai",
    "tensorflow",
    "コミュニケーション",
    "チーム",
    "論文",
    "データ分析",
    "時系列予測",
    "linux",
    "aws",
    "scikit-learn",
    "sql",
    "docker",
    "git",
    "gcp",
    "tableau",
    "power bi",
    "深層学習",
    "r" #because we dont wanna get a R n
]

vacancies_table = pd.read_csv(VACANCIES_PROCESSED_ROUTE, index_col='id')
skills_counted = {}
for vacancy_id in vacancies_table.index:
    vacancy_text = vacancies_table.loc[vacancy_id, 'text'].lower()
    for skill in skills:

        if skill == "r":
            if vacancy_text[-2:] == " r":
                skills_counted["r"] = skills_counted.get("r", 0) + 1
            elif vacancy_text[:2] == "r ":
                skills_counted["r"] = skills_counted.get("r", 0) + 1
            elif " r " in vacancy_text:
                skills_counted["r"] = skills_counted.get("r", 0) + 1
        elif skill in vacancy_text:
            skills_counted[skill] = skills_counted.get(skill, 0) + 1

skills_counted_pandas_col = pd.Series(skills_counted, name = "Count of skills").sort_values(ascending=False)
print(skills_counted_pandas_col)