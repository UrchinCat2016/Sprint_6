import allure

from locators.home_locators import HomeLocators
from pages.base_page import BasePage
from pages.order_page import OrderPage


class HomePage(BasePage):
    @allure.step("Открыть вопрос {number} и прочитать ответ")
    def faq_answer(self, number):
        self.click(HomeLocators.question(number))
        return self.visible(HomeLocators.answer(number)).text

    @allure.step("Начать заказ через кнопку {entry}")
    def start_order(self, entry):
        self.click(HomeLocators.ORDER_BUTTONS[entry])
        return OrderPage(self.driver)

    @allure.step("Дождаться главной страницы Самоката")
    def wait_loaded(self):
        self.visible(HomeLocators.FAQ)
