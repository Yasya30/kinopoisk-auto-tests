import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def pytest_configure(config):
    config.addinivalue_line("markers", "ui: UI-тесты")
    config.addinivalue_line("markers", "api: API-тесты")


@pytest.fixture
def api_client():
    from api.kinopoisk_api import KinopoiskAPI
    return KinopoiskAPI()


@pytest.fixture
def driver():
    """Фикстура для браузера с обходом защиты"""
    options = Options()
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)

    driver = webdriver.Chrome(options=options)
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture(autouse=True)
def wait_between_tests():
    """Задержка между тестами для обхода капчи"""
    time.sleep(3)
    