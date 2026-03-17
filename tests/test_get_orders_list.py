import requests
from data.order_data import OrderData
from urls import BASE_URL
from API import CREATE_ORDER_API, LOGIN_USER_API
import allure

class TestGetOrdersList:
    
    @allure.title('Проверка API "Получение заказов конкретного пользователя" c авторизацией - позитивный кейс')
    def test_get_orders_list_athorized_user_positive(self, user):

        with allure.step('Отправляем запрос на логин пользователя'):
            response_login = requests.post(f"{BASE_URL}{LOGIN_USER_API}", data=user)

        with allure.step('Сохраняем accessToken'):
            accessToken = response_login.json()["accessToken"]

        with allure.step('Отправляем запрос на создание заказа #1'):
            requests.post(f"{BASE_URL}{CREATE_ORDER_API}", json=OrderData.ORDER_DATA_1, headers={'Authorization': accessToken})

        with allure.step('Отправляем запрос на создание заказа #2'):
            requests.post(f"{BASE_URL}{CREATE_ORDER_API}", json=OrderData.ORDER_DATA_1, headers={'Authorization': accessToken})

        with allure.step('Отправляем запрос на получение списка заказов с accessToken'):
            response = requests.get(f"{BASE_URL}{CREATE_ORDER_API}", headers={'Authorization': accessToken})

        r = response.json()

        assert response.status_code == 200
        assert True == r["success"]
        assert 2 == r["total"]
        assert 2 == r["totalToday"]


    @allure.title('Проверка API "Получение заказов конкретного пользователя" без авторизации - негативный кейс')
    def test_get_orders_list_unathorized_user_negative(self):

        with allure.step('Отправляем запрос на создание заказа'):
            requests.post(f"{BASE_URL}{CREATE_ORDER_API}", json=OrderData.ORDER_DATA_1)

        with allure.step('Отправляем запрос на получение списка заказов'):
            response = requests.get(f"{BASE_URL}{CREATE_ORDER_API}")

        r = response.json()

        assert response.status_code == 401
        assert False == r["success"]
        assert "You should be authorised" == r["message"]