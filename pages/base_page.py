from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    """Базовый класс для всех Page Object"""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self, url: str):
        """Открыть URL в браузере"""
        self.driver.get(url)
        return self

    def find_element(self, locator):
        """Найти элемент с ожиданием"""
        return self.wait.until(EC.presence_of_element_located(locator))

    def click(self, locator):
        """Кликнуть по элементу"""
        self.find_element(locator).click()
        return self

    def input_text(self, locator, text: str):
        """Ввести текст в поле"""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)
        return self

    def get_text(self, locator) -> str:
        """Получить текст элемента"""
        return self.find_element(locator).text
    