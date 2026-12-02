import pytest
from selenium import webdriver

from data import WAIT_TIMEOUT
from pages.home_page import HomePage


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", help="Запуск Firefox без окна")


@pytest.fixture
def driver(request):
    options = webdriver.FirefoxOptions()
    if request.config.getoption("--headless"):
        options.add_argument("-headless")
    browser = webdriver.Firefox(options=options)
    try:
        browser.set_window_size(1920, 1080)
        browser.set_page_load_timeout(WAIT_TIMEOUT)
        HomePage(browser).open()
        yield browser
    finally:
        browser.quit()
