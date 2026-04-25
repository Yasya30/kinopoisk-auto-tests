import allure
import pytest
from api.kinopoisk_api import KinopoiskAPI


@allure.feature("API. Кинопоиск")
class TestKinopoiskAPI:

    # === ПОЗИТИВНЫЕ ТЕСТЫ (4 штуки) ===

    @allure.title("Успешный поиск фильма по названию")
    @allure.story("Поиск фильмов")
    @pytest.mark.api
    def test_search_movie_positive(self, api_client):
        """P1: Поиск существующего фильма"""
        response = api_client.search_movie("Интерстеллар")
        assert response.status_code == 200
        assert response.json()["total"] > 0

    @allure.title("Успешное получение фильма по ID")
    @allure.story("Получение информации")
    @pytest.mark.api
    def test_get_movie_by_id_positive(self, api_client):
        """P2: Запрос существующего ID"""
        response = api_client.get_movie_by_id(301)
        assert response.status_code == 200
        assert response.json()["id"] == 301
        assert response.json()["name"] == "Матрица"

    @allure.title("Пагинация работает корректно")
    @allure.story("Пагинация")
    @pytest.mark.api
    def test_pagination_positive(self, api_client):
        """P3: Проверка постраничного вывода"""
        response = api_client.get_top_movies(page=2, limit=5)
        assert response.status_code == 200
        data = response.json()
        assert data["page"] == 2
        assert len(data["docs"]) <= 5

    @allure.title("Фильтрация по году выпуска")
    @allure.story("Фильтрация")
    @pytest.mark.api
    def test_filter_by_year_positive(self, api_client):
        """P4: Проверка корректности фильтра"""
        response = api_client.get_movies_by_year(2020, limit=5)
        assert response.status_code == 200
        for movie in response.json()["docs"]:
            assert movie["year"] == 2020

    # === НЕГАТИВНЫЕ ТЕСТЫ (5 штук) ===

    @allure.title("Поиск по несуществующему названию")
    @allure.story("Негативные сценарии")
    @pytest.mark.api
    def test_search_nonexistent_movie_negative(self, api_client):
        """N1: Поиск заведомо отсутствующего фильма"""
        response = api_client.search_movie("xyz123abc")
        assert response.status_code == 200
        assert response.json()["total"] == 0

    @allure.title("Запрос с невалидным ID")
    @allure.story("Негативные сценарии")
    @pytest.mark.api
    def test_get_movie_by_invalid_id_negative(self, api_client):
        """N2: Запрос несуществующего ID"""
        response = api_client.get_movie_by_id(0)
        # API возвращает 400, когда ID = 0
        assert response.status_code == 400

    @allure.title("Поиск с пустой строкой")
    @allure.story("Негативные сценарии")
    @pytest.mark.api
    def test_search_empty_string_negative(self, api_client):
        """N3: Поиск с пустым запросом"""
        response = api_client.search_movie("")
        assert response.status_code == 200
        # Пустой запрос обычно возвращает 0 результатов или топ фильмы
        assert "docs" in response.json()

    @allure.title("Слишком большой лимит в запросе")
    @allure.story("Негативные сценарии")
    @pytest.mark.api
    def test_too_large_limit_negative(self, api_client):
        """N4: Проверка обработки некорректных параметров"""
        response = api_client.get_top_movies(page=1, limit=200)
        assert response.status_code == 200
        # Проверяем, что ответ есть (валидация прошла)
        assert "docs" in response.json()

    @allure.title("Запрос с отрицательной страницей")
    @allure.story("Негативные сценарии")
    @pytest.mark.api
    def test_negative_page_negative(self, api_client):
        """N5: Запрос с отрицательным номером страницы"""
        response = api_client.get_top_movies(page=-1, limit=5)
        assert response.status_code in [200, 400]
        