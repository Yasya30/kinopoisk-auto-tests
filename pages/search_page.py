from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from pages.movie_page import MoviePage


class SearchPage(BasePage):
    """Страница результатов поиска"""

    FIRST_MOVIE_TITLE = (By.CSS_SELECTOR, ".element .name a")
    ALL_MOVIE_TITLES = (By.CSS_SELECTOR, ".element .name a")

    def wait_for_results(self):
        self.wait.until(EC.presence_of_element_located(self.FIRST_MOVIE_TITLE))
        return self

    def get_first_movie_title(self) -> str:
        self.wait_for_results()
        return self.get_text(self.FIRST_MOVIE_TITLE)

    def get_all_movie_titles(self) -> list:
        """Получить названия всех фильмов на странице"""
        self.wait_for_results()
        titles = self.driver.find_elements(*self.ALL_MOVIE_TITLES)
        return [title.text for title in titles]

    def open_first_movie(self) -> MoviePage:
        self.wait_for_results()
        self.click(self.FIRST_MOVIE_TITLE)
        return MoviePage(self.driver)
    