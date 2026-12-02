from selenium.webdriver.common.by import By


class BaseLocators:
    COOKIE_ACCEPT = (By.ID, "rcc-confirm-button")
    SCOOTER_LOGO = (By.CSS_SELECTOR, "a[class*='Header_LogoScooter']")
    YANDEX_LOGO = (By.CSS_SELECTOR, "a[class*='Header_LogoYandex']")
