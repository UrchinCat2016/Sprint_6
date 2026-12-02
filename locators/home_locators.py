from selenium.webdriver.common.by import By


class HomeLocators:
    FAQ = (By.CLASS_NAME, "accordion")
    ORDER_BUTTONS = {
        "top": (By.XPATH, "(//button[normalize-space()='Заказать'])[1]"),
        "bottom": (By.XPATH, "(//button[normalize-space()='Заказать'])[2]"),
    }

    @staticmethod
    def question(number):
        return By.ID, f"accordion__heading-{number - 1}"

    @staticmethod
    def answer(number):
        return By.ID, f"accordion__panel-{number - 1}"
