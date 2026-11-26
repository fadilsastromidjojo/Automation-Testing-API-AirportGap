import requests
from config.config import *
from data.data import EXPECTED_DATA

def test_get_airport_id():
    response = requests.get(f"{base_url}/airports/KIX")
    json_response = response.json()
    assert response.status_code == 200
    assert json_response["data"]["id"] == EXPECTED_DATA["airport_id"]
    assert json_response["data"]["type"] == EXPECTED_DATA["type"]
    assert json_response["data"]["attributes"]["name"] == EXPECTED_DATA["name"]
    assert json_response["data"]["attributes"]["country"] == EXPECTED_DATA["country"]
    assert json_response["data"]["attributes"]["city"] == EXPECTED_DATA["city"]
    assert json_response["data"]["attributes"]["iata"] == EXPECTED_DATA["iata"]
    assert json_response["data"]["attributes"]["icao"] == EXPECTED_DATA["icao"]
    assert json_response["data"]["attributes"]["latitude"] == EXPECTED_DATA["latitude"]
    assert json_response["data"]["attributes"]["longitude"] == EXPECTED_DATA["longtitude"]
    assert json_response["data"]["attributes"]["altitude"] == EXPECTED_DATA["altitude"]
    assert json_response["data"]["attributes"]["timezone"] == EXPECTED_DATA["timezone"]

def test_get_airport_with_invalid_airport_id():
    response = requests.get(f"{base_url}/airports/KLQ")
    assert response.status_code == 404