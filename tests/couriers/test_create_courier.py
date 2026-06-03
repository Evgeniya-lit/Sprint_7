import pytest
import allure
from conftest import api

class TestCreateCourier:

    @allure.title("Успешное создание курьера")
    def test_create_courier_success(self, api, created_and_delete_courier):
       courier_data, courier_id, response = created_and_delete_courier
       login_response, status_code = api.courier_login(login=courier_data["login"],password=courier_data["password"])
       assert status_code == 200 and login_response.get("id") == courier_id and response == {"ok": True}

    @allure.title("Нельзя создать двух идентичных курьеров")
    def test_cannot_create_two_identical_couriers(self, api, created_and_delete_courier):
        courier_data, courier_id, response = created_and_delete_courier
        courier_data_2, status_code_2 = api.create_courier(params=courier_data)
        assert status_code_2 == 409 and courier_data_2["message"] == "Этот логин уже используется. Попробуйте другой."

    @allure.title("Для создания курьера необходимо передать все обязательные поля")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_requires_all_fields(self, api, missing_field):
        full_data = api.generate_courier_data()
        incomplete_data = full_data.copy()
        del incomplete_data[missing_field]
        courier_data, status_code = api.create_courier(params=incomplete_data)
        assert status_code == 400 and courier_data["message"] == "Недостаточно данных для создания учетной записи"

    @allure.title("Нельзя создать курьера с существующим логином")
    def test_cannot_create_courier_with_duplicate_login(self, api, created_and_delete_courier):
        first_courier_data, first_courier_id, _ = created_and_delete_courier
        duplicate_data = api.generate_courier_data().copy()
        duplicate_data["login"] = first_courier_data["login"]
        response_2, status_code_2 = api.create_courier(params=duplicate_data)
        assert status_code_2 == 409 and response_2.get("message") == "Этот логин уже используется. Попробуйте другой."