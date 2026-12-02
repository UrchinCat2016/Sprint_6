import allure
from selenium.webdriver.common.keys import Keys

from helpers import delivery_date
from locators.order_locators import OrderLocators
from pages.base_page import BasePage


class OrderPage(BasePage):
    @allure.step("Дождаться формы заказа")
    def wait_loaded(self):
        self.visible(OrderLocators.CUSTOMER_FIELDS["name"])

    @allure.step("Заполнить данные получателя")
    def fill_customer(self, order):
        for field, locator in OrderLocators.CUSTOMER_FIELDS.items():
            self.fill(locator, order[field])
        self.fill(OrderLocators.METRO, order["metro"])
        self.click(OrderLocators.metro_option(order["metro"]))
        self.click(OrderLocators.NEXT)

    @allure.step("Заполнить данные аренды")
    def fill_rental(self, order):
        self.fill(
            OrderLocators.DELIVERY_DATE, delivery_date(order["days_ahead"]), Keys.ENTER
        )
        self.click(OrderLocators.PERIOD)
        self.click(OrderLocators.period_option(order["period"]))
        self.click(OrderLocators.color(order["color"]))
        self.fill(OrderLocators.COMMENT, order["comment"])

    @allure.step("Оформить и подтвердить заказ")
    def create_order(self, order):
        self.fill_customer(order)
        self.fill_rental(order)
        self.click(OrderLocators.SUBMIT)
        self.click(OrderLocators.CONFIRM)
        return self.visible(OrderLocators.SUCCESS).text.splitlines()[0]
