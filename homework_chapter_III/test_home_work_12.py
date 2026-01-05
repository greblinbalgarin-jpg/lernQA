'''
Необходимо написать тест, который делает запрос на метод: https://playground.learnqa.ru/api/homework_header
Этот метод возвращает headers с каким-то значением. Необходимо с помощью функции print() понять что за headers и с каким значением,
и зафиксировать это поведение с помощью assert
Чтобы pytest не игнорировал print() необходимо использовать ключик "-s": python -m pytest -s my_test.py
'''
import requests

class TestLenString:


    def testSerchSecretHeader(self):
        secretHeader = "Some secret value"
        respose = requests.get("https://playground.learnqa.ru/api/homework_header")
        SerchSecretHeader = respose.headers.get("x-secret-homework-header")
        assert secretHeader == SerchSecretHeader, f"{secretHeader} is not equal to {SerchSecretHeader}"
