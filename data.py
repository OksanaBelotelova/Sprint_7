from helpers import GenerateCourier

class Endpoint:
    CREATE_COURIER = 'https://qa-scooter.praktikum-services.ru/api/v1/courier'
    COURIER_LOGIN = 'https://qa-scooter.praktikum-services.ru/api/v1/courier/login'
    CREATE_ORDER = 'https://qa-scooter.praktikum-services.ru/api/v1/orders'
    GET_ORDERS_LIST = 'https://qa-scooter.praktikum-services.ru/api/v1/orders'
    DELETE_COURIER = 'https://qa-scooter.praktikum-services.ru/api/v1/courier'
    ACCEPT_ORDER = 'https://qa-scooter.praktikum-services.ru/api/v1/orders/accept'
    GET_ORDER = 'https://qa-scooter.praktikum-services.ru/api/v1/orders?limit=1&page=0'
    GET_ORDER_BY_TRACK = 'https://qa-scooter.praktikum-services.ru/api/v1/orders/track'


class ExistingUser:
    existing_user = {
                    'login' : "BelotelovaOksana",
                    'password' : "1234",
                    'firstName' : "Oksana"
                    }
    
    existing_id = {
                 "id": 606478
                }

    existing_login = {
                    'login' : existing_user['login'],
                    'password' : GenerateCourier.generate_random_string(10),
                    'first_name' : GenerateCourier.generate_random_string(10)
                    }
    
    incorrect_login = {
                    'login' : "BelotelovaOkana",
                    'password' : "1234",
                    }       
    
    incorrect_password = {
                    'login' : "BelotelovaOksana",
                    'password' : "12345",
                    }
    
    courier_without_login = {
                    'login' : "",
                    'password' : "1234",
                    }
    
    courier_without_password = {
                    'login' : "BelotelovaOksana",
                    'password' : ""
                    }
    

class Order:
    order_data = [("Oksana", "Belotelova", "Konoha, 142 apt.", 4, "+7 800 355 35 35", 5, "2025-10-10", "Это тестовый заказ", ["BLACK"]),
                  ("Oksana", "Belotelova", "Konoha, 142 apt.", 4, "+7 987 354 56 54", 5, "2025-10-10", "Это тестовый заказ", ["GRAY"]),
                  ("Oksana", "Belotelova", "Konoha, 142 apt.", 4, "+7 965 343 87 65", 5, "2025-10-10", "Это тестовый заказ", ["BLACK", "GRAY"]),
                  ("Oksana", "Belotelova", "Konoha, 142 apt.", 4, "+7 983 268 53 88", 5, "2025-10-10", "Это тестовый заказ", [])]


