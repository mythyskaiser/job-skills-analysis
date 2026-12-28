import pandas as pd
from datetime import date
from pathlib import Path
import os
import json

from data_arbeitnow import get_dataframe
from fetch_arbeitnow import parse_jsons

pd.set_option('display.max_colwidth', None)
pd.set_option('display.max_columns', None)

LABELED_DATA_PATH = "data/arbeitnow_labels.csv"
SNAPSHOT_DATE = "2026-12-24"
DATA_RAW_API = Path(f"data/raw_api/{SNAPSHOT_DATE}")
pages_num = 10

# parse_jsons(pages_num)
data = get_dataframe(SNAPSHOT_DATE, pages_num)

junior_synonims_default = (
    r"\b(?:junior|internship|intern|trainee|graduate|entry level|working student)\b"
)
junior_synonims_inwords = (
    r"werkstudent|praktikum|praktikant|berufseinsteiger|einsteiger|absolvent"
)

ml_data_synonims_default = (
    r"\b(?:data|ml|machine learning|ai|ki|maschinelles lernen)\b"
)
ml_data_synonims_inwords = (
    r"daten|maschinenlernen"
)
mask_junior_default = data["title"].str.contains((junior_synonims_default), case=False, na=False)
mask_junior_inwords = data["title"].str.contains((junior_synonims_inwords), case=False, na=False)
mask_junior = mask_junior_default | mask_junior_inwords
mask_data_ml_default = data["title"].str.contains(ml_data_synonims_default, case=False, na=False)
mask_data_ml_inwords = data["title"].str.contains(ml_data_synonims_inwords, case=False, na=False)
mask_data_ml = mask_data_ml_default | mask_data_ml_inwords
mask_mldata_junior = mask_junior & mask_data_ml

print("Data/ML vacancies amount(by title):", mask_data_ml.sum())
print("Junior vacancies amount(by title):", mask_junior.sum())
print("Data/ML Junior vacancies amount(by title):", mask_mldata_junior.sum())

# print(data[mask_data_ml]["title"])
# print(data[mask_junior]["title"])
# print(data[mask_mldata_junior][['slug', 'title', 'company_name', 'location']])
# print(data[mask_mldata_junior].loc[754, 'description'])
if os.path.exists(LABELED_DATA_PATH):
    print(f"{LABELED_DATA_PATH} already exists")
else:
    data[mask_mldata_junior][['slug', 'title', 'company_name', 'location']].to_csv(LABELED_DATA_PATH, index_label="id")