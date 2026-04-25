import allure
import pytest
from pages.main_page import MainPage


@allure.feature("UI. Кинопоиск")
class TestKinopoiskUI:

    @pytest.mark.ui
    @allure.title("Поиск фильма по полному названию")
    @allure.story("Поиск")
    def test_search_movie_by_full_name(self, driver):
        """Проверка поиска фильма 'Интерстеллар'"""
        with allure.step("Ввести название фильма в поиск"):
            main_page = MainPage(driver)
            search_page = main_page.search("Интерстеллар")

        with allure.step("Проверить, что в результатах есть искомый фильм"):
            titles = search_page.get_all_movie_titles()
            assert any("Интерстеллар" in title for title in titles), "Фильм не найден"

    @pytest.mark.ui
    @allure.title("Поиск фильма на английском языке")
    @allure.story("Поиск")
    def test_search_english_movie(self, driver):
        """Проверка поиска фильма 'Inception'"""
        with allure.step("Ввести английское название фильма"):
            main_page = MainPage(driver)
            search_page = main_page.search("Inception")

        with allure.step("Проверить, что в результатах есть искомый фильм"):
            titles = search_page.get_all_movie_titles()
            assert any("Начало" in title or "Inception" in title for title in titles), "Фильм не найден"

    @pytest.mark.ui
    @allure.title("Главная страница открывается")
    @allure.story("Навигация")
    def test_main_page_opens(self, driver):
        """Проверка доступности главной страницы"""
        with allure.step("Открыть главную страницу Кинопоиска"):
            driver.get("https://www.kinopoisk.ru")
        
        with allure.step("Проверить, что страница загрузилась"):
            assert "Кинопоиск" in driver.title or "Кино" in driver.title

    @pytest.mark.ui
    @allure.title("Страница топ-250 фильмов открывается")
    @allure.story("Навигация")
    def test_top250_page_opens(self, driver):
        """Проверка доступности страницы топ-250"""
        with allure.step("Открыть страницу топ-250 фильмов"):
            driver.get("https://www.kinopoisk.ru/lists/top250/")
        
        with allure.step("Проверить, что страница загрузилась"):
            assert "250" in driver.title or "Топ" in driver.title

    @pytest.mark.ui
    @allure.title("Страница новинок кино открывается")
    @allure.story("Навигация")
    def test_new_movies_page_opens(self, driver):
        """Проверка доступности страницы новинок"""
        with allure.step("Открыть страницу новинок"):
            driver.get("https://www.kinopoisk.ru/new/")
        
        with allure.step("Проверить, что страница загрузилась"):
            assert "kinopoisk.ru" in driver.current_url
            