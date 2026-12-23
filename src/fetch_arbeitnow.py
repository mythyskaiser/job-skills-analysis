import json
from pathlib import Path
import requests

PARSED_JSON = "data/raw_api/"

res = requests.get('https://www.arbeitnow.com/api/job-board-api')
res_json = res.json() 

# print(res) # <Response [200]>
# print(res_json) # json file
# print(type(res_json)) # <class 'list'>
# print(res_json.keys()) # dict_keys(['data', 'links, 'meta'])
# print(type(res_json["data"])) # <class 'list'>
# print(res_json["data"]) # data's

Path(PARSED_JSON).mkdir(parents=True, exist_ok=True)
with open(f"{PARSED_JSON}arbeitnow_page1.json", "w", encoding="utf-8") as f:
    json.dump(res_json, f, ensure_ascii=False, indent=4)


slugs = [next(iter(d.values())) for d in res_json["data"]]
print(slugs)
print(len(res_json["data"]))