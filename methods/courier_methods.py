import json
import allure
import requests
import random
import string
from data import BASE_URL, COURIER_URL

class CourierMethods:

    def __init__(self):
        self.url = f'{BASE_URL}{COURIER_URL}'

    @allure.step("Создать курьера")
    def create_courier(self, params=None):
        if params is None:
            params = self.generate_courier_data()
        response = requests.post(f'{self.url}', data=params)
        return response.json(), response.status_code

    @allure.step("Логин курьера в системе")
    def courier_login(self, login, password):
        response = requests.post(f'{self.url}/login', data={"login": login, "password": password})
        try:
            return response.json(), response.status_code
        except json.JSONDecodeError:
            return response.text, response.status_code

    @staticmethod
    def generate_courier_data():
        def generate_random_string(length):
            letters = string.ascii_lowercase
            return ''.join(random.choice(letters) for i in range(length))
        return {
            "login": generate_random_string(10),
            "password": generate_random_string(10),
            "firstName": generate_random_string(10)
        }

    @allure.step("Создать валидного курьера")
    def create_valid_courier(self, api):
        login = "test_user_12"
        password = "pass123"
        response, status = api.courier_login(login=login, password=password)
        if status != 200:
            courier_data = api.generate_courier_data()
            courier_data["login"] = login
            courier_data["password"] = password
            response, status = api.create_courier(params=courier_data)
        return login, password, status

    @allure.step("Удалить курьера")
    def courier_delete(self, courier_id):
        response_delete = requests.delete(f'{self.url}/{courier_id}')
        return response_delete.json(), response_delete.status_code