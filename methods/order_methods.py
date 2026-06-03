import random
import allure
import string
import requests
from datetime import date, timedelta
from data import BASE_URL, ORDER_URL, METRO_STATIONS, COLORS

class OrderMethods:

    def __init__(self):
        self.url = f'{BASE_URL}{ORDER_URL}'

    @allure.step("Создать заказ")
    def create_order(self, params=None):
        if params is None:
            params = self.generate_order_data()
        response = requests.post(f'{self.url}', json=params)
        return response.json(), response.status_code

    @staticmethod
    def generate_order_data():
        def generate_random_string(length):
            return ''.join(random.choice(string.ascii_lowercase) for _ in range(length))
        delivery_date = (date.today() + timedelta(days=random.randint(1, 30))).isoformat()
        return {
            "firstName": generate_random_string(8).capitalize(),
            "lastName": generate_random_string(10).capitalize(),
            "address": f"{generate_random_string(10).capitalize()} st., {random.randint(1, 200)}",
            "metroStation": random.choice(METRO_STATIONS),
            "phone": f"+7{random.randint(900, 999)}{random.randint(1000000, 9999999)}",
            "rentTime": random.randint(1, 7),
            "deliveryDate": delivery_date,
            "comment": f"Комментарий к заказу {generate_random_string(6)}",
            "color": random.sample(COLORS, random.randint(1, 2))
        }

    @allure.step("Получить track заказа")
    def get_order_by_track(self, track):
        params = {"t": track}
        response = requests.get(f'{self.url}/track', params=params)
        return response.json(), response.status_code

    @allure.step("Отменить заказ")
    def cancel_order(self, track):
        payload = {"track": track}
        response = requests.put(f'{self.url}/cancel', json=payload)
        return response.json(), response.status_code

    @allure.step("Получить список заказов")
    def get_list_orders(self, params=None):
        response = requests.get(f'{self.url}', params=params)
        return response.json(), response.status_code