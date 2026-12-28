import pandas as pd
from pathlib import Path
import json
import os
from datetime import date


#getting dataframe from parsed json files
def get_dataframe(SNAPSHOT_DATE: str = "2026-12-24", pages_num: int = 10) -> pd.DataFrame:
    DATA_RAW_API = Path(f"data/raw_api/{SNAPSHOT_DATE}/")
    data = pd.DataFrame()
    pages = list(DATA_RAW_API.glob("arbeitnow_page*.json"))
    if len(pages) != pages_num:
        raise ValueError(f"There is {pages_num-len(pages)} (+lost/-added) data")
    for page in pages:
        with open(page, "r", encoding="utf-8") as f:
            raw_data = json.load(f)
        raw_data_df = pd.DataFrame(raw_data["data"])
        print(raw_data_df.shape)
        data = pd.concat([data, raw_data_df], ignore_index=True)
    data = data.drop_duplicates(subset=["slug"])
    return data