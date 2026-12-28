import pandas as pd
from datetime import date
from pathlib import Path
import os

from data_arbeitnow import get_dataframe

pd.set_option('display.max_colwidth', None)
pd.set_option('display.max_columns', None)

LABELED_DATA_PATH = "data/arbeitnow_labels.csv"
SELECTED_DATA_PATH = "data/arbeitnow_selected.csv"
SNAPSHOT_DATE = "2026-12-24"
DATA_RAW_API = Path(f"data/raw_api/{SNAPSHOT_DATE}")
pages_num = 10

# data = get_dataframe(SNAPSHOT_DATE, pages_num)
data_raw = get_dataframe(SNAPSHOT_DATE,pages_num)
data_explored = pd.read_csv(LABELED_DATA_PATH, encoding="utf-8", index_col="id")
data_selected = data_explored[data_explored["keep"] == "yes"]
data_selected_all_columns = data_raw[data_raw["slug"].isin(data_selected["slug"])]
print(data_selected_all_columns)
if os.path.exists(SELECTED_DATA_PATH):
    print(f"{SELECTED_DATA_PATH} already exists")
else:
    data_selected_all_columns.to_csv(SELECTED_DATA_PATH, index_label="id")