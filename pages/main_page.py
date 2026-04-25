from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.search_page import SearchPage


class MainPage(BasePage):
    """Главная страница Кинопоиска"""

    SEARCH_INPUT = (By.NAME, "kp_query")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")

    def search(self, query: str) -> SearchPage:
        """Выполнить поиск через прямой переход на страницу результатов"""
        self.driver.get(f"https://www.kinopoisk.ru/index.php?kp_query={query}")
        return SearchPage(self.driver)

    @property
    def search_button(self):
        """Кнопка поиска"""
        return self.find_element(self.SEARCH_BUTTON)
    
    