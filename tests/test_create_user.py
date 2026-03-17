import pytest
import requests
from data.user_data import UserData
from urls import BASE_URL
from API import CREATE_USER_API
import allure

class TestCreateUser:

    @allure.title('Проверка API "Создание пользователя" - позитивный кейс')
    def test_create_user_positive(self, new_user):

        with allure.step('Отправляем запрос на создание пользователя'):
            response = requests.post(f"{BASE_URL}{CREATE_USER_API}", data=new_user)

        r = response.json()

        assert response.status_code == 200
        assert True == r["success"]
        assert new_user["email"] == r["user"]["email"]
        assert new_user["name"] == r["user"]["name"]
        assert "Bearer" in r["accessToken"]
        assert len(r["refreshToken"]) > 0
    
    @allure.title('Проверка API "Создание пользователя" без одного из обязательных полей в реквесте - негативный кейс')
    @pytest.mark.parametrize(
        'payload', 
        [
            UserData.USER_DATA_1,
            UserData.USER_DATA_2,
            UserData.USER_DATA_3
        ]
    )
    def test_create_user_without_required_field_negative(self, payload):

        with allure.step('Отправляем запрос на создание пользователя'):
            response = requests.post(f"{BASE_URL}{CREATE_USER_API}", data=payload)

        r = response.json()

        assert response.status_code == 403
        assert False == r["success"]
        assert "Email, password and name are required fields" == r["message"]


    @allure.title('Проверка API "Создание пользователя" с дублирующимися данными - негативный кейс')
    def test_create_user_duplicate_negative(self, new_user):

        with allure.step('Отправляем запрос на создание пользователя'):
            response = requests.post(f"{BASE_URL}{CREATE_USER_API}", data=new_user)        

        with allure.step('Повторно отправляем запрос на создание пользователя с такими же данными как в предыдущем шаге'):
            response_duplicate = requests.post(f"{BASE_URL}{CREATE_USER_API}", data=new_user)

        r = response_duplicate.json()

        assert response_duplicate.status_code == 403
        assert False == r["success"]
        assert "User already exists" == r["message"]