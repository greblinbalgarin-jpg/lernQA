import requests
#
''' 
1. Делает http-запрос любого типа без параметра method, описать что будет выводиться в этом случае.
    
Метод сравнивает тип запроса с параметром-названием запроса
запрос возращает 200, но текст содержит указание, 
на то, что параметр не соответствует типу запроса
'''
print("Отправляем запросы без параметра method")
respose_post = requests.post("https://playground.learnqa.ru/ajax/api/compare_query_type")
print(respose_post.text)
respose_get = requests.get("https://playground.learnqa.ru/ajax/api/compare_query_type")
print(respose_get.text)
respose_put = requests.put("https://playground.learnqa.ru/ajax/api/compare_query_type")
print(respose_put.text)
respose_delete = requests.delete("https://playground.learnqa.ru/ajax/api/compare_query_type")
print(respose_delete.text)

#
"""
2. Делает http-запрос не из списка. Например, HEAD. Описать что будет выводиться в этом случае.

запрос HEAD не описан для данного метода, возращает код 400
"""
print("Отправляем запрос не предусмотренный методом")
response_head = requests.head("https://playground.learnqa.ru/ajax/api/compare_query_type")
print(response_head)

#
"""
3. Делает запрос с правильным значением method. Описать что будет выводиться в этом случае.

запрос возращает 200, текст содержит информацию о успехе  
"""
print("Отправляем запросы с правильным параметром method")
payload = {"method":"POST"}
respose = requests.post("https://playground.learnqa.ru/ajax/api/compare_query_type", data=payload)
print(respose.text)

payload = {"method":"GET"}
respose = requests.get("https://playground.learnqa.ru/ajax/api/compare_query_type", params=payload)
print(respose.text)

payload = {"method":"PUT"}
respose = requests.put("https://playground.learnqa.ru/ajax/api/compare_query_type", data=payload)
print(respose.text)

payload = {"method":"DELETE"}
respose = requests.delete("https://playground.learnqa.ru/ajax/api/compare_query_type", data=payload)
print(respose.text)
#
"""
4. С помощью цикла проверяет все возможные сочетания реальных типов запроса и значений параметра method. 
Например с GET-запросом передает значения параметра method равное ‘GET’, затем ‘POST’, ‘PUT’, ‘DELETE’ и так далее. 
И так для всех типов запроса. Найти такое сочетание, когда реальный тип запроса не совпадает со значением параметра, 
но сервер отвечает так, словно все ок. Или же наоборот, когда типы совпадают, но сервер считает, что это не так.
"""
print("Ищем ошибки в обработке параметра method")
text_error = "Wrong method provided"
text_ok = """{"success":"!"}"""
method_dict = ["POST", "GET","PUT", "DELETE"]
for method_dict in method_dict:
    payload = {"method":method_dict}
    respose = requests.post("https://playground.learnqa.ru/ajax/api/compare_query_type", data=payload)
    if respose.text != text_error and method_dict != "POST":
        print(f"Параметр {method_dict} не вызывает ошибки в post-запросе")
        print(respose.status_code)
        print(respose.text)
    if respose.text != text_ok and method_dict == "POST":
        print(f"Параметр {method_dict} вызывает ошибки в post-запросе")

    respose = requests.get("https://playground.learnqa.ru/ajax/api/compare_query_type", params=payload)
    if respose.text != text_error and method_dict != "GET":
        print(f"Параметр {method_dict} не вызывает ошибки в get-запросе")
    if respose.text != text_ok and method_dict == "GET":
        print(f"Параметр {method_dict} вызывает ошибки в get-запросе")

    respose = requests.put("https://playground.learnqa.ru/ajax/api/compare_query_type", data=payload)
    if respose.text != text_error and method_dict != "PUT":
        print(f"Параметр {method_dict} не вызывает ошибки в put-запросе")
    if respose.text != text_ok and method_dict == "PUT":
        print(f"Параметр {method_dict} вызывает ошибки в put-запросе")

    respose = requests.delete("https://playground.learnqa.ru/ajax/api/compare_query_type", data=payload)
    if respose.text != text_error and method_dict != "DELETE":
        print(f"Параметр {method_dict} не вызывает ошибки в delete-запросе")
    if respose.text != text_ok and method_dict == "DELETE":
        print(f"Параметр {method_dict} вызывает ошибки в delete-запросе")