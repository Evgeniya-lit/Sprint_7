import json
import allure
import requests
from helpers import generate_random_string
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
        return {
            "login": generate_random_string(10),
            "password": generate_random_string(10),
            "firstName": generate_random_string(10)
        }

    @allure.step("Создать валидного курьера")
    def create_valid_courier(self, api):
        courier_data = api.generate_courier_data()
        courier_data["login"] = "test_user_12"
        courier_data["password"] = "pass123"
        response, status = api.create_courier(params=courier_data)
        return courier_data["login"], courier_data["password"], status

    @allure.step("Удалить курьера")
    def courier_delete(self, courier_id):
        response_delete = requests.delete(f'{self.url}/{courier_id}')
        return response_delete.json(), response_delete.status_code