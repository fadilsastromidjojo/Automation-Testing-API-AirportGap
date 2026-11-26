import requests
from config.config import *

def test_get_airports():
    response = requests.get(f"{base_url}/airports")
    assert response.status_code == 200
    print(response.status_code)
    print(response.text)