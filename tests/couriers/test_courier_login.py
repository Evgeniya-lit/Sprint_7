import allure
import pytest
from data import LOGIN_ERROR_TEST_CASES
class TestCourierLogin:

    @allure.title("Курьер может авторизоваться")
    def test_courier_can_login(self, api, created_and_delete_courier):
        courier_data, courier_id, _ = created_and_delete_courier
        login_response, login_status = api.courier_login(
            login=courier_data["login"],
            password=courier_data["password"]
        )
        assert login_status == 200 and "id" in login_response and login_response.get("id") == courier_id

    @allure.title("Ошибки при авторизации")
    @pytest.mark.parametrize("login, password, expected_error_code", LOGIN_ERROR_TEST_CASES)
    def test_login_errors(self, api, courier_exists, login, password, expected_error_code):
        response, status = api.courier_login(login=login, password=password)
        error_message = response.get("message", response.get("error", ""))
        assert status == expected_error_code and status != 200 and error_message


