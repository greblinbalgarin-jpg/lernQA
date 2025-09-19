import json


message = [{"message":"This is the first message","timestamp":"2021-06-04 16:40:53"},{"message":"And this is a second message","timestamp":"2021-06-04 16:41:01"}]

json_text = json.loads(json.dumps(message[1]))

key = "message"
if key in json_text:
    print(json_text[key])
else:
    print(f"Ключа {key} в JSON нет")