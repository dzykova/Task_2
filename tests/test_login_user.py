import requests
from data.user_data import UserData
from urls import BASE_URL
from API import LOGIN_USER_API
import allure

class TestLoginUser:

    @allure.title('Проверка API "Логин пользователя" - позитивный кейс')
    def test_login_user_positive(self, user):

        with allure.step('Отправляем запрос на логин пользователя'):
            response = requests.post(f"{BASE_URL}{LOGIN_USER_API}", data=user)

        r = response.json()

        assert response.status_code == 200
        assert True == r["success"]
        assert user["email"] == r["user"]["email"]
        assert "Bearer" in r["accessToken"]
        assert len(r["refreshToken"]) > 0

    @allure.title('Проверка API "Логин пользователя" с неверным логином и паролем - негативный кейс')
    def test_login_user_with_incorrect_login_password_negative(self):

        with allure.step('Отправляем запрос на логин пользователя'):
            response = requests.post(f"{BASE_URL}{LOGIN_USER_API}", data=UserData.USER_DATA_4)

        r = response.json()

        assert response.status_code == 401
        assert False == r["success"]
        assert "email or password are incorrect" == r["message"]