BASE_URL = 'https://qa-scooter.education-services.ru'
COURIER_URL = '/api/v1/courier/'
ORDER_URL = '/api/v1/orders/'

TEXT_ERROR_ALL_FIELDS = 'Недостаточно данных для создания учетной записи'
TEXT_ERROR_DUPLICAT_COURIER = 'Этот логин уже используется. Попробуйте другой.'

LOGIN_ERROR_TEST_CASES = [
    ("", "pass123", 400),
    ("test_user_12", "", 400),
    ("", "", 400),
    ("test_user_12", "wrong_pass", 404),
    ("nonexistent", "pass123", 404),
    (12345, "pass123", 404),
    ("test_user_12", 12345, 404),
    ("nonexistent", "wrong_pass", 404)
]
METRO_STATIONS = [
    "Черкизовская",
    "Преображенская площадь",
    "Сокольники",
    "Красносельская",
    "Комсомольская",
    "Красные ворота",
    "Чистые пруды",
    "Лубянка",
    "Охотный ряд"
]

COLORS = ["BLACK", "GREY"]

COLOR_TEST = [
    ["GREY"],
    ["BLACK"],
    ["BLACK", "GREY"],
    []
]
