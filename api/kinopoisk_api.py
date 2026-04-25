import requests
import os
from dotenv import load_dotenv

load_dotenv()


class KinopoiskAPI:
    """Класс для работы с API Кинопоиска"""

    def __init__(self):
        self.base_url = os.getenv("API_URL", "https://api.kinopoisk.dev")
        self.token = os.getenv("API_TOKEN")
        self.headers = {
            "X-API-KEY": self.token,
            "Content-Type": "application/json"
        }

    def search_movie(self, query: str, limit: int = 10):
        """Поиск фильма по названию"""
        url = f"{self.base_url}/v1.4/movie/search"
        params = {"query": query, "limit": limit}
        response = requests.get(url, headers=self.headers, params=params)
        return response

    def get_movie_by_id(self, movie_id: int):
        """Получение информации о фильме по ID"""
        url = f"{self.base_url}/v1.4/movie/{movie_id}"
        response = requests.get(url, headers=self.headers)
        return response

    def get_top_movies(self, page: int = 1, limit: int = 10):
        """Получение топовых фильмов"""
        url = f"{self.base_url}/v1.4/movie"
        params = {"page": page, "limit": limit, "rating.kp": "7-10"}
        response = requests.get(url, headers=self.headers, params=params)
        return response

    def get_movies_by_year(self, year: int, limit: int = 10):
        """Получение фильмов по году выпуска"""
        url = f"{self.base_url}/v1.4/movie"
        params = {"year": year, "limit": limit}
        response = requests.get(url, headers=self.headers, params=params)
        return response
    