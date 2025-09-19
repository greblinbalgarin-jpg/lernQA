import requests
respose = requests.get("https://playground.learnqa.ru/api/hello")
print(respose.text)

