import pandas as pd
import numpy as np
from text_utils import html_to_text

SELECTED_DATA_PATH = "data/arbeitnow_selected.csv"

data = pd.read_csv(SELECTED_DATA_PATH, index_col="id")
data["description"] = data["description"].apply(html_to_text)