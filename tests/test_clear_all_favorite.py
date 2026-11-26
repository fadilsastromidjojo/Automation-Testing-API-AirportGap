import requests
from config.config import *

def test_clear_all_favorite(token):
    headers = {
        "Authorization": f"Bearer {token}"
    }
    response = requests.delete(f"{base_url}/favorites/clear_all",headers=headers)
    assert response.status_code == 204

def test_clear_all_favorite_with_invalid_token():
    headers = {
        "Authorization": "Bearer invalid_token"
    }
    response = requests.delete(f"{base_url}/favorites/clear_all",headers=headers)
    assert response.status_code == 401