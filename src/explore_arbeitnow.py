import pandas as pd
from datetime import date
from pathlib import Path
import os
import json


date = str(input())

PATH_JSON = f"data/raw_api/arbeitnow_page_{date}.json"
# print(os.path.exists(PATH_JSON)) # True

with open(PATH_JSON, "r", encoding="utf-8") as f:
    raw_data = json.load(f)


data = pd.DataFrame(raw_data["data"])
print(data.columns)
print(data.shape)

mask_junior = data["title"].str.contains(("junior"), case=False, na=False)
mask_data_ml = data["title"].str.contains(("data|ml"), case=False, na=False)
mask_mldata_junior = mask_junior & mask_data_ml
print("Data/ML vacancies amount(by title):", mask_data_ml.sum())
print("Junior vacancies amount(by title):", mask_junior.sum())
print("Data/ML Junior vacancies amount(by title):", mask_mldata_junior.sum())

print(data[mask_data_ml]["title"])
print(data[mask_junior]["title"])
print(data[mask_mldata_junior]["title"])