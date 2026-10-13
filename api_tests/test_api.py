"""
API-тесты для jsonplaceholder.typicode.com
На основе api_demo.py
"""
import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"


class TestPosts:
    """Тесты для /posts"""

    def test_get_all_posts(self):
        """GET /posts — получение всех постов"""
        resp = requests.get(f"{BASE_URL}/posts")
        assert resp.status_code == 200
        data = resp.json()
        assert len(data) == 100
        assert "title" in data[0]

    def test_get_single_post(self):
        """GET /posts/1 — получение одного поста"""
        resp = requests.get(f"{BASE_URL}/posts/1")
        assert resp.status_code == 200
        data = resp.json()
        assert data["id"] == 1
        assert data["userId"] == 1

    def test_get_nonexistent_post(self):
        """GET /posts/999 — несуществующий пост"""
        resp = requests.get(f"{BASE_URL}/posts/999")
        assert resp.status_code == 404

    def test_create_post(self):
        """POST /posts — создание поста"""
        payload = {"userId": 1, "title": "Новый пост", "body": "Тело поста"}
        resp = requests.post(f"{BASE_URL}/posts", json=payload)
        assert resp.status_code == 201
        data = resp.json()
        assert data["title"] == "Новый пост"

    def test_update_post(self):
        """PUT /posts/1 — обновление поста"""
        payload = {"id": 1, "userId": 1, "title": "Обновлён", "body": "Новое тело"}
        resp = requests.put(f"{BASE_URL}/posts/1", json=payload)
        assert resp.status_code == 200
        data = resp.json()
        assert data["title"] == "Обновлён"

    def test_delete_post(self):
        """DELETE /posts/1 — удаление поста"""
        resp = requests.delete(f"{BASE_URL}/posts/1")
        assert resp.status_code == 200

    def test_response_time(self):
        """Проверка времени ответа"""
        import time
        start = time.time()
        requests.get(f"{BASE_URL}/posts/1")
        elapsed = time.time() - start
        assert elapsed < 60.0, f"Ответ слишком долгий: {elapsed:.3f} сек"