from urllib.parse import urlsplit

import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from data import BASE_URL, WAIT_TIMEOUT
from locators.base_locators import BaseLocators


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, WAIT_TIMEOUT)

    @property
    def url(self):
        return urlsplit(self.driver.current_url)._replace(query="", fragment="").geturl()

    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center',behavior:'instant'});", element
        )
        self.wait.until(lambda browser: browser.execute_script("""
            const rect = arguments[0].getBoundingClientRect();
            return arguments[0].contains(document.elementFromPoint(
                rect.left + rect.width / 2, rect.top + rect.height / 2
            ));
        """, element))
        element.click()

    def fill(self, locator, *values):
        self.visible(locator).send_keys(*values)

    @allure.step("Открыть главную страницу Самоката")
    def open(self):
        self.driver.get(BASE_URL)
        self.click(BaseLocators.COOKIE_ACCEPT)

    @allure.step("Нажать логотип Самоката")
    def click_scooter_logo(self):
        self.click(BaseLocators.SCOOTER_LOGO)

    @allure.step("Открыть сайт по логотипу Яндекса в новом окне")
    def open_yandex(self):
        original_handles = self.driver.window_handles
        self.click(BaseLocators.YANDEX_LOGO)
        self.wait.until(EC.new_window_is_opened(original_handles))
        new_handle = (set(self.driver.window_handles) - set(original_handles)).pop()
        self.driver.switch_to.window(new_handle)
        self.wait.until(lambda browser: browser.execute_script(
            "return document.readyState === 'complete' "
            "&& Boolean(document.title && document.body?.innerText.trim());"
        ))
        return self.url
