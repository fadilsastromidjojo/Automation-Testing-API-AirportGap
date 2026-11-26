import pytest
import requests
from config.config import base_url
from data.data import *

@pytest.fixture
def token():
    user = LOGIN_DATA["valid_user"]
    response = requests.post(f"{base_url}/tokens",params=user)
    assert response.status_code == 200
    return response.json()["token"]

# @pytest.fixture
# def favorite_id(token):
#     headers = {
#         "Authorization": f"Bearer {token}"
#     }
#     payload = PAYLOAD_DATA["create_favorite_airport"]
#     response = requests.post(f"{base_url}/favorites",headers=headers,json=payload)
#     assert response.status_code == 201
#     return response.json()["favorite_id"]