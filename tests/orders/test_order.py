import pytest
import allure
from conftest import order_api
from data import COLOR_TEST

class TestOrders:

    @allure.title("Создание заказа с указанием цвета")
    @pytest.mark.parametrize("color", COLOR_TEST)
    def test_create_order_with_colors(self, create_and_cancel_order, order_api, color):
        order_data = order_api.generate_order_data()
        order_data["color"] = color
        response, status, track = create_and_cancel_order(order_data)
        assert status == 201 and 'track' in response

    @allure.title("Получить список заказов")
    def test_get_list_orders(self, order_api):
        response, status_code = order_api.get_list_orders()
        assert 'orders' in response and isinstance(response['orders'], list) and len(response['orders']) > 0



