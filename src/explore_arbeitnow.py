import pandas as pd
from datetime import date
from pathlib import Path
import os
import json

SNAPSHOT_DATE = "2026-12-23"

PATH_JSON = f"data/raw_api/arbeitnow_page_{SNAPSHOT_DATE}.json"
# print(os.path.exists(PATH_JSON)) # True

with open(PATH_JSON, "r", encoding="utf-8") as f:
    raw_data = json.load(f)


data = pd.DataFrame(raw_data["data"])
print(data.columns)
print(data.shape)


#german words are usually made like a puzzle = A + B = AB, for that we do another mask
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

print(data[mask_data_ml]["title"])
print(data[mask_junior]["title"])
print(data[mask_mldata_junior]["title"])