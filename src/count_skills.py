import pandas as pd
from pathlib import Path
import re
import matplotlib.pyplot as plt

TXT_ROUTE = "data/raw/"
DATA_PROCESSED = "data/processed"
VACANCIES_RAW_ROUTE = "data/vacancies.csv"
VACANCIES_PROCESSED_ROUTE = "data/processed/vacancies_processed.csv"

def has_skill(text:str, skill:str) -> bool:
    '''
    Func that checks does skill include into a text, return True or False
    '''
    escaped = re.escape(skill) #it does need to words who has special symbols
    pattern = rf"(?<!\w){escaped}(?!\w)"
    return bool(re.search(pattern, text, flags=re.IGNORECASE | re.ASCII))

def barchart_skills(skills_dict: dict):
    '''
    Func that does an barchart of skills by including into an vacancies text
    '''
    skills_dict_copy = skills_dict.copy()
    skills_dict_barchart = dict(sorted(skills_dict_copy.items(), key=lambda item: item[1]))
    fig, ax = plt.subplots()
    bars = ax.barh(skills_dict_barchart.keys(), skills_dict_barchart.values(), color = 'orange', height = 0.6)
    ax.bar_label(bars, padding=3)

    ax.set_xlabel('Кол-во вакансий по навыкам')
    ax.set_title(f'Востребованность навыка в ML из {len(vacancies_table_raw)} собранных вакансий в job-агрегаторах')

    Path("reports").mkdir(parents=True, exist_ok=True)
    fig.savefig("reports/skills.png", dpi=300, bbox_inches = "tight")
    plt.close(fig)


# Adding text column in the vacancies.csv
vacancies_table_raw = pd.read_csv(VACANCIES_RAW_ROUTE, index_col='id')

vacancies_text = []
for vacancy_id in vacancies_table_raw.index:
    file_path = f"{TXT_ROUTE}{vacancy_id}.txt"

    with open(file_path, "r", encoding="utf-8") as file:
        #in there we have to have files where first row(0 by index) is filled by a link
        next(file,None)
        text = file.read()
        vacancies_text.append(" ".join(text.splitlines()))

vacancies_table_raw['text'] = vacancies_text
Path(DATA_PROCESSED).mkdir(parents=True, exist_ok=True)
vacancies_table_raw.to_csv(VACANCIES_PROCESSED_ROUTE)

# Counting an certain Skills amount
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
    vacancy_text = vacancies_table.loc[vacancy_id, 'text']
    for skill in skills:
        if has_skill(vacancy_text, skill):
            skills_counted[skill] = skills_counted.get(skill, 0) + 1
        else:
            skills_counted[skill] = skills_counted.get(skill, 0)

skills_counted_pandas_col = pd.Series(skills_counted, name = "Count of skills").sort_values(ascending=False)

#getting an barchart of skills by what counted
barchart_skills(skills_counted)