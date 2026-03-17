import requests
from data.user_data import UserData
from urls import BASE_URL
from API import CREATE_USER_API, LOGIN_USER_API, UPDATE_USER_API
import allure

class TestUpdateUser:
    
    @allure.title('Проверка API "Изменение данных пользователя" c авторизацией - позитивный кейс')
    def test_update_athorized_user_positive(self, user):

        with allure.step('Отправляем запрос на логин пользователя'):
            response_login = requests.post(f"{BASE_URL}{LOGIN_USER_API}", data=user)

        with allure.step('Сохраняем accessToken'):
            accessToken = response_login.json()["accessToken"]

        with allure.step('Отправляем запрос на изменение данных пользователя с accessToken'):
            response = requests.patch(f"{BASE_URL}{UPDATE_USER_API}", json=UserData.USER_DATA_5, headers={'Authorization': accessToken})

        r = response.json()

        assert response.status_code == 200
        assert True == r["success"]
        assert UserData.USER_DATA_5["email"] == r["user"]["email"]
        assert UserData.USER_DATA_5["name"] == r["user"]["name"]

    @allure.title('Проверка API "Изменение данных пользователя" без авторизации - негативный кейс')
    def test_update_unathorized_user_negative(self, new_user):

        with allure.step('Отправляем запрос на создание пользователя'):
            response = requests.post(f"{BASE_URL}{CREATE_USER_API}", data=new_user)

        with allure.step('Отправляем запрос на изменение данных пользователя'):
            response = requests.patch(f"{BASE_URL}{UPDATE_USER_API}", json=UserData.USER_DATA_5)

        r = response.json()

        assert response.status_code == 401
        assert False == r["success"]
        assert "You should be authorised" == r["message"]