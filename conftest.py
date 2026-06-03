import pytest
from methods.courier_methods import CourierMethods
from methods.order_methods import OrderMethods

@pytest.fixture
def api():
    return CourierMethods()

@pytest.fixture
def courier_exists(api):
    login, password, status = api.create_valid_courier(api)
    yield
    response, status = api.courier_login(login=login, password=password)
    if status == 200:
        courier_id = response.get("id")
        api.courier_delete(courier_id)

@pytest.fixture
def created_and_delete_courier(api):
    courier_data = api.generate_courier_data()
    response, status = api.create_courier(params=courier_data)
    login_response, login_status = api.courier_login(login=courier_data["login"],password=courier_data["password"])
    courier_id = None
    if login_status == 200:
        courier_id = login_response.get("id")
    yield courier_data, courier_id, response
    if courier_id:
        api.courier_delete(courier_id)

@pytest.fixture
def order_api():
    return OrderMethods()

@pytest.fixture
def create_and_cancel_order(order_api):
    created_orders = []
    def _create_order(params=None):
        response_json, status_code = order_api.create_order(params)
        track = response_json.get("track")
        if track:
            created_orders.append(track)
        return response_json, status_code, track
    yield _create_order
    for track in created_orders:
        order_api.cancel_order(track)

