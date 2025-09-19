from zipimport import path_sep

import requests

respose = requests.get("https://playground.learnqa.ru/api/long_redirect")

print("Количество редиректов: " + str(len(respose.history)))
print("Конечный адрес: " + respose.history[len(respose.history)-1].url)