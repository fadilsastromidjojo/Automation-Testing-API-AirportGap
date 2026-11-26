import requests
from config.config import *
from data.data import PAYLOAD_DATA

def test_create_favorite_airport(token):
    headers = {
        "Authorization": f"Bearer {token}"
    }
    payload = PAYLOAD_DATA["update_data_airport"]
    response = requests.patch(f"{base_url}/favorites/49000",headers=headers,json=payload)
    assert response.status_code == 404
    print(response.status_code)
    print(response.text)