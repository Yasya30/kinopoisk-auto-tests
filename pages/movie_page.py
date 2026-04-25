from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class MoviePage(BasePage):
    """Страница фильма"""

    MOVIE_TITLE = (By.CSS_SELECTOR, "h1")
    MOVIE_YEAR = (By.CSS_SELECTOR, "a[href*='year']")
    MOVIE_DESCRIPTION = (By.CSS_SELECTOR, "div[class*='synopsis']")
    SIMILAR_SECTION = (By.XPATH, "//div[contains(text(), 'Похожие')]")

    def get_title(self) -> str:
        """Возвращает название фильма"""
        return self.get_text(self.MOVIE_TITLE)

    def get_year(self) -> str:
        """Возвращает год выпуска"""
        try:
            return self.get_text(self.MOVIE_YEAR)
        except:
            return ""

    def get_description(self) -> str:
        """Возвращает описание фильма"""
        try:
            return self.get_text(self.MOVIE_DESCRIPTION)
        except:
            return ""

    def get_similar_movies_section(self):
        """Возвращает элемент блока 'Похожие фильмы'"""
        try:
            return self.find_element(self.SIMILAR_SECTION)
        except:
            return None
        