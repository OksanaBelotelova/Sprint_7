import pytest
from data import ExistingUser
from src.stocks_API import StocksApi
from helpers import GenerateCourier

class TestAcceptOrder:

    def test_accept_order(self):
        get_order_response = StocksApi.get_order()
        get_order_response_data = get_order_response.json()
        order_id = get_order_response_data["orders"][0]["id"]
        accept_order_response = StocksApi.accept_order(order_id, ExistingUser.existing_id["id"])

        assert accept_order_response.status_code == 200
        assert accept_order_response.json() == {"ok": True}

    
    def test_accept_order_without_courier_id(self):
        get_order_response = StocksApi.get_order()
        get_order_response_data = get_order_response.json()
        order_id = get_order_response_data["orders"][0]["id"]
        accept_order_response = StocksApi.accept_order(order_id, '')
        
        assert accept_order_response.status_code == 400
        assert accept_order_response.json() == {
                                            "code": 400,
                                            "message": "Недостаточно данных для поиска"
                                            }

    
    @pytest.mark.xfail(reason='response_two.status_code == 400 this a bug')
    def test_accept_order_without_order_id(self):
        response = StocksApi.accept_order('', ExistingUser.existing_id["id"])
        
        #здесь баг, в postman  и в тестах актуальный результат { "code": 404, "message": "Not Found."}
        assert response.status_code == 400
        assert response.json() == {
                                            "code": 400,
                                            "message": "Недостаточно данных для поиска"
                                            }
        
   
    def test_accept_order_with_wrong_courier_id(self):
        get_order_response = StocksApi.get_order()
        get_order_response_data = get_order_response.json()
        order_id = get_order_response_data["orders"][0]["id"]
        courier_id = GenerateCourier.generate_id(self)
        accept_order_response = StocksApi.accept_order(order_id, courier_id["id"])
        
        assert accept_order_response.status_code == 404
        assert accept_order_response.json() == {
                                "code": 404,
                                "message": "Курьера с таким id не существует"
                                }
    
    
    def test_accept_order_with_wrong_order_id(self):
        order_id = GenerateCourier.generate_id(self)
        accept_order_response = StocksApi.accept_order(order_id["id"], ExistingUser.existing_id["id"])
        
        assert accept_order_response.status_code == 404
        assert accept_order_response.json() == {
                                "code": 404,
                                "message": "Заказа с таким id не существует"
                                }