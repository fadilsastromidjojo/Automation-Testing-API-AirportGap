import requests
from config.config import *
from data.data import LOGIN_DATA

def test_post_token_using_valid_data():
    user = LOGIN_DATA["valid_user"]
    response = requests.post(f"{base_url}/tokens",params=user)
    assert response.status_code == 200
    json_response = response.json()
    assert json_response["token"] is not None
    print(response.status_code)
    print(response.text)
    
def test_post_token_using_invalid_data():
    user = LOGIN_DATA["invalid_user"]
    response = requests.post(f"{base_url}/tokens",params=user)
    print(response.status_code)
    print(response.text)
    assert response.status_code == 401

def test_post_token_using_invalid_email():
    user = LOGIN_DATA["invalid_without_email"]
    response = requests.post(f"{base_url}/tokens",params=user)
    print(response.status_code)
    print(response.text)
    assert response.status_code == 401

def test_post_token_using_invalid_password():
    user = LOGIN_DATA["invalid_without_password"]
    response = requests.post(f"{base_url}/tokens",params=user)
    print(response.status_code)
    print(response.text)
    assert response.status_code == 401