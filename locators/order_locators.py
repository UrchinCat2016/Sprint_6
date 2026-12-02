from selenium.webdriver.common.by import By


class OrderLocators:
    CUSTOMER_FIELDS = {
        "name": (By.CSS_SELECTOR, "input[placeholder='* Имя']"),
        "surname": (By.CSS_SELECTOR, "input[placeholder='* Фамилия']"),
        "address": (By.CSS_SELECTOR, "input[placeholder='* Адрес: куда привезти заказ']"),
        "phone": (By.CSS_SELECTOR, "input[placeholder='* Телефон: на него позвонит курьер']"),
    }
    METRO = (By.CSS_SELECTOR, "input[placeholder='* Станция метро']")
    NEXT = (By.XPATH, "//button[normalize-space()='Далее']")
    DELIVERY_DATE = (By.CSS_SELECTOR, "input[placeholder='* Когда привезти самокат']")
    PERIOD = (By.CLASS_NAME, "Dropdown-control")
    COMMENT = (By.CSS_SELECTOR, "input[placeholder='Комментарий для курьера']")
    SUBMIT = (
        By.XPATH,
        "//div[contains(@class,'Order_Buttons')]/button[normalize-space()='Заказать']",
    )
    CONFIRM = (
        By.XPATH,
        "//div[contains(@class,'Order_Modal')]//button[normalize-space()='Да']",
    )
    SUCCESS = (
        By.XPATH,
        "//div[contains(@class,'Order_ModalHeader') "
        "and starts-with(normalize-space(),'Заказ оформлен')]",
    )

    @staticmethod
    def metro_option(name):
        return (
            By.XPATH,
            "//button[contains(@class,'select-search__option')]"
            f"[.//div[normalize-space()='{name}']]",
        )

    @staticmethod
    def period_option(text):
        return By.XPATH, f"//div[@class='Dropdown-option' and normalize-space()='{text}']"

    @staticmethod
    def color(value):
        return By.ID, value
