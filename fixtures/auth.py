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

# Fixture untuk menambah data favorite airport dengan id yang dinamis
@pytest.fixture
def favorite_id(token):
    headers = {
        "Authorization": f"Bearer {token}"
    }
    payload = PAYLOAD_DATA["create_favorite_airport_for_fixture"]
    response = requests.post(f"{base_url}/favorites",headers=headers,json=payload)
    assert response.status_code == 201
    fav_id = response.json()["data"]["id"]
    yield fav_id

    # hapus otomatis setelah test selesai
    requests.delete(f"{base_url}/favorites/{fav_id}", headers=headers)