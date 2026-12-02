import allure
import pytest

from data import ORDER_CASES, ORDER_SUCCESS_TITLE
from pages.home_page import HomePage


class TestOrder:
    @allure.title("Успешное оформление заказа: {param_id}")
    @pytest.mark.parametrize("order", ORDER_CASES)
    def test_order_is_created(self, driver, order):
        order_page = HomePage(driver).start_order(order["entry"])
        message = order_page.create_order(order)
        assert message == ORDER_SUCCESS_TITLE
