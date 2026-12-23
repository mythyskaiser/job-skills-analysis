import pandas as pd
from datetime import date
from pathlib import Path
import os
import json


today = date.today()

PATH_JSON = f"data/raw_api/arbeitnow_page_{today}.json"
# print(os.path.exists(PATH_JSON)) # True

with open(PATH_JSON, "r", encoding="utf-8") as f:
    raw_data = json.load(f)


data = pd.DataFrame(raw_data["data"])
print(data.columns)
print(data.shape)

mask_ignore_case = data["title"].str.contains(("junior|data"), case=False, na=False)

print("Junior/Data vacancies amount(by title):", mask_ignore_case.sum())
print(data[mask_ignore_case]["title"])