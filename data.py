import pytest


BASE_URL = "https://qa-scooter.education-services.ru/"
WAIT_TIMEOUT = 30
ORDER_SUCCESS_TITLE = "Заказ оформлен"
DZEN_URL = "https://dzen.ru/"

FAQ_CASES = [
    pytest.param(1, "400 рублей", id="price"),
    pytest.param(2, "один самокат", id="multiple-scooters"),
    pytest.param(3, "оплатите заказ курьеру", id="rental-start"),
    pytest.param(4, "завтрашнего дня", id="delivery-date"),
    pytest.param(5, "позвонить в поддержку", id="change-order"),
    pytest.param(6, "восемь суток", id="charger"),
    pytest.param(7, "Штрафа не будет", id="cancellation"),
    pytest.param(8, "Московской области", id="delivery-area"),
]

ORDER_CASES = [
    pytest.param({
        "entry": "top", "name": "Иван", "surname": "Иванов",
        "address": "Москва, улица Тестовая, дом 1", "metro": "Черкизовская",
        "phone": "+79000000001", "days_ahead": 2, "period": "двое суток",
        "color": "black", "comment": "Учебный заказ 1",
    }, id="top-black"),
    pytest.param({
        "entry": "bottom", "name": "Пётр", "surname": "Петров",
        "address": "Москва, улица Тестовая, дом 2", "metro": "Сокольники",
        "phone": "+79000000002", "days_ahead": 5, "period": "трое суток",
        "color": "grey", "comment": "Учебный заказ 2",
    }, id="bottom-grey"),
]
