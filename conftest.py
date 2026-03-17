import pytest
import requests
import random
import string
import uuid
from urls import BASE_URL
from API import CREATE_USER_API, LOGIN_USER_API, UPDATE_USER_API

@pytest.fixture
def new_user():
    
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    def generate_email():
        return f"test_{uuid.uuid4().hex}@gmail.com"

    email = generate_email()
    password = generate_random_string(10)
    name = generate_random_string(10)

    payload = {
        "email": email,
        "password": password,
        "name": name
    }

    yield payload

    # teardown
    payload_login = {
        "email": payload["email"],
        "password": payload["password"]
    }

    response_login = requests.post(f"{BASE_URL}{LOGIN_USER_API}", data=payload_login)

    if response_login.status_code == 200:
        accessToken = response_login.json()["accessToken"]
        requests.delete(f"{BASE_URL}{UPDATE_USER_API}", headers={'Authorization': accessToken})

@pytest.fixture
def user():
    
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    def generate_email():
        return f"test_{uuid.uuid4().hex}@gmail.com"

    email = generate_email()
    password = generate_random_string(10)
    name = generate_random_string(10)

    payload = {
        "email": email,
        "password": password,
        "name": name
    }

    response = requests.post(f"{BASE_URL}{CREATE_USER_API}", data=payload)
    accessToken = response.json()["accessToken"]

    yield {
        "email": email,
        "password": password
    }

    # teardown
    requests.delete(f"{BASE_URL}{UPDATE_USER_API}", headers={'Authorization': accessToken})