import requests
import json
import time

respose = requests.get("https://playground.learnqa.ru/ajax/api/longtime_job")
print(respose.text)
json_text = json.loads(respose.text)
token = json_text["token"]
seconds = json_text["seconds"]
respose = requests.get("https://playground.learnqa.ru/ajax/api/longtime_job", params={"token": token})
print(respose.text)
time.sleep(int(seconds))
respose = requests.get("https://playground.learnqa.ru/ajax/api/longtime_job", params={"token": token})
print(respose.text)