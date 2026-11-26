import requests
from config.config import *
from data.data import PAYLOAD_DATA

def test_create_favorite_airport(token):
    headers = {
        "Authorization": f"Bearer {token}"
    }
    payload = PAYLOAD_DATA["create_favorite_airport"]
    response = requests.post(f"{base_url}/favorites",headers=headers,json=payload)
    print(response.status_code)
    print(response.text)
    assert response.status_code == 201

def test_create_favorite_airport_without_token():
    payload = PAYLOAD_DATA["create_favorite_airport"]
    response = requests.post(f"{base_url}/favorites",json=payload)
    print(response.status_code)
    print(response.text)
    assert response.status_code == 401

def test_create_favorite_airport_with_invalid_token():
    headers = {
        "Authorization": "Bearer token_salah"
    }
    payload = PAYLOAD_DATA["create_favorite_airport"]
    response = requests.post(f"{base_url}/favorites",headers=headers,json=payload)
    print(response.status_code)
    print(response.text)
    assert response.status_code == 401

def test_create_favorite_airport_with_data_existing(token):
    headers = {
        "Authorization": f"Bearer {token}"
    }
    payload = PAYLOAD_DATA["create_favorite_airport"]
    response = requests.post(f"{base_url}/favorites",headers=headers,json=payload)
    print(response.status_code)
    print(response.text)
    assert response.status_code == 422