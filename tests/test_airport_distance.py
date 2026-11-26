import requests
from config.config import *
from data.data import PAYLOAD_DATA

def test_airport_distance():
    payload = PAYLOAD_DATA["distance_airport"]
    response = requests.post(f"{base_url}/airports/distance",json=payload)
    assert response.status_code == 200
    print(response.status_code)
    print(response.text)

def test_airport_distance_with_invalid_airport():
    payload = PAYLOAD_DATA["distance_airport_invalid_data"]
    response = requests.post(f"{base_url}/airports/distance",json=payload)
    assert response.status_code == 422
    print(response.status_code)
    print(response.text)