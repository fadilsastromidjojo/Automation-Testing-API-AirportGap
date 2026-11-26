import requests
from config.config import *

def test_get_favorite_airports(token):
    headers = {
        "Authorization": f"Bearer {token}"
    }
    response = requests.get(f"{base_url}/favorites",headers=headers)
    assert response.status_code == 200
    print(response.status_code)
    print(response.text)

def test_get_favorite_airports_with_invalid_token():
    headers = {
        "Authorization": "Bearer token_salah"
    }
    response = requests.get(f"{base_url}/favorites",headers=headers)
    assert response.status_code == 401
    print(response.status_code)
    print(response.text)