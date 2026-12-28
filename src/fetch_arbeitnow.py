import json
from pathlib import Path
import requests
from datetime import date
import os
import random
import time

def parse_jsons(pages: int = 10):
    today = date.today()
    PARSED_JSON = f"data/raw_api/{today}/"


    Path(PARSED_JSON).mkdir(parents=True, exist_ok=True)

    # parsing our vacancies
    link_next = "4112"
    for page in range(1, pages + 1):
        
        FILE_PATH = f"{PARSED_JSON}arbeitnow_page{page}.json"
        requests_params = {
            "page": page
        }

        if link_next is None:
            break

        if os.path.exists(FILE_PATH):
            print(f"{FILE_PATH} already exists")
            continue
        
        res = requests.get(f"https://www.arbeitnow.com/api/job-board-api", requests_params, timeout=(5,10))
        res.raise_for_status()
        res_json = res.json()
        link_next = res_json["links"]["next"]
        # print(res) # <Response [200]>
        # print(res_json) # json file
        # print(type(res_json)) # <class 'list'>
        # print(res_json.keys()) # dict_keys(['data', 'links, 'meta'])
        # print(type(res_json["data"])) # <class 'list'>
        # print(res_json["data"]) # data's
        with open(FILE_PATH, "w", encoding="utf-8") as f:
            json.dump(res_json, f, ensure_ascii=False, indent=4)
        slugs = [d["slug"] for d in res_json["data"]]

        # print(slugs)
        # print(len(res_json["data"]))
        # print(res_json["meta"]["current_page_url"], "actual", page) # https://www.arbeitnow.com/api/job-board-api?page=1 actual 0

        #delay for not spaming an API
        if page < pages:
            delay = random.uniform(2.0, 3.0)
            time.sleep(delay)

def main() -> None:
    parse_jsons()
    
if __name__ == "__main__":
    main()