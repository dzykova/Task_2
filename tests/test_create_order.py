import requests
from data.order_data import OrderData
from urls import BASE_URL
import allure

class TestCreateOrder:
    
    @allure.title('Проверка API "Создание заказа" без авторизации - позитивный кейс')
    def test_create_order_unathorized_user_positive(self):

        with allure.step('Отправляем запрос на создание заказа'):
            response = requests.post(f"{BASE_URL}/api/orders", json=OrderData.ORDER_DATA_1)

        r = response.json()

        assert response.status_code == 200
        assert True == r["success"]
        assert "Люминесцентный традиционный-галактический бургер" == r["name"]
        assert r["order"]["number"] > 0

    @allure.title('Проверка API "Создание заказа" c авторизацией - позитивный кейс')
    def test_create_order_athorized_user_positive(self, user):

        with allure.step('Отправляем запрос на логин пользователя'):
            response_login = requests.post(f"{BASE_URL}/api/auth/login", data=user)

        with allure.step('Сохраняем accessToken'):
            accessToken = response_login.json()["accessToken"]

        with allure.step('Отправляем запрос на создание заказа с accessToken'):
            response = requests.post(f"{BASE_URL}/api/orders", json=OrderData.ORDER_DATA_1, headers={'Authorization': accessToken})

        r = response.json()

        assert response.status_code == 200
        assert True == r["success"]
        assert "Люминесцентный традиционный-галактический бургер" == r["name"]
        assert "ingredients" in r["order"]
        assert "Филе Люминесцентного тетраодонтимформа" == r["order"]["ingredients"][0]["name"]
        assert "Соус традиционный галактический" == r["order"]["ingredients"][1]["name"]
        assert user["email"] == r["order"]["owner"]["email"]
        assert "done" == r["order"]["status"]
        assert r["order"]["number"] > 0
        assert 1003 == r["order"]["price"]

    @allure.title('Проверка API "Создание заказа" без ингредиентов - негативный кейс')
    def test_create_order_without_ingredients_negative(self):

        with allure.step('Отправляем запрос на создание заказа'):
            response = requests.post(f"{BASE_URL}/api/orders")

        r = response.json()

        assert response.status_code == 400
        assert False == r["success"]
        assert "Ingredient ids must be provided" == r["message"]

    @allure.title('Проверка API "Создание заказа" с неверным хешем ингредиента - негативный кейс')
    def test_create_order_with_incorrect_ingredient_id_negative(self):

        with allure.step('Отправляем запрос на создание заказа'):
            response = requests.post(f"{BASE_URL}/api/orders", json=OrderData.ORDER_DATA_2)

        assert response.status_code == 500