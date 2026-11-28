import requests
from config.config import *

def test_clear_favorite_airports_by_id(token, favorite_id):
    headers = {
        "Authorization": f"Bearer {token}"
    }
    response = requests.delete(f"{base_url}/favorites/{favorite_id}",headers=headers)
    assert response.status_code == 204
    print(response.status_code)
    print(response.text)

def test_clear_favorite_airports_with_invalid_id(token):
    headers = {
        "Authorization": f"Bearer {token}"
    }
    response = requests.delete(f"{base_url}/favorites/48",headers=headers)
    assert response.status_code == 404
    print(response.status_code)
    print(response.text)

def test_clear_favorite_airports_with_invalid_token(favorite_id):
    headers = {
        "Authorization": "Bearer token_salah"
    }
    response = requests.delete(f"{base_url}/favorites/{favorite_id}",headers=headers)
    assert response.status_code == 401
    print(response.status_code)
    print(response.text)