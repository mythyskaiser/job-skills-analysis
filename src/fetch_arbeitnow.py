import json
from pathlib import Path
import requests
from datetime import date
import os



today = date.today()

PARSED_JSON = "data/raw_api/"
FILE_PATH = f"{PARSED_JSON}arbeitnow_page_{today}.json"
Path(PARSED_JSON).mkdir(parents=True, exist_ok=True)


# parsing our vacancies
if os.path.exists(FILE_PATH):
    print("today's file already exists")
    pass

else:
    res = requests.get('https://www.arbeitnow.com/api/job-board-api')
    res.raise_for_status()
    res_json = res.json()
# print(res) # <Response [200]>
# print(res_json) # json file
# print(type(res_json)) # <class 'list'>
# print(res_json.keys()) # dict_keys(['data', 'links, 'meta'])
# print(type(res_json["data"])) # <class 'list'>
# print(res_json["data"]) # data's
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(res_json, f, ensure_ascii=False, indent=4)

    slugs = [d.get("slug") for d in res_json["data"]]
    print(slugs)
    print(len(res_json["data"]))