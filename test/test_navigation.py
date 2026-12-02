import allure

from data import BASE_URL, DZEN_URL
from pages.home_page import HomePage


class TestNavigation:
    @allure.title("Логотип Самоката возвращает с заказа на главную")
    def test_scooter_logo_opens_home_page(self, driver):
        home = HomePage(driver)
        order = home.start_order("top")
        order.wait_loaded()
        order.click_scooter_logo()
        home.wait_loaded()
        assert home.url == BASE_URL

    @allure.title("Логотип Яндекса открывает главную Дзена в новом окне")
    def test_yandex_logo_opens_dzen_in_new_window(self, driver):
        address = HomePage(driver).open_yandex()
        assert address == DZEN_URL
