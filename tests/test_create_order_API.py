import pytest
from data import Order
from src.stocks_API import StocksApi

class TestCreateOrder:

    @pytest.mark.parametrize("firstName, lastName, address, metroStation, phone, rentTime, deliveryDate, comment, color", Order.order_data)
    def test_create_order(self,firstName, lastName, address, metroStation, phone, rentTime, deliveryDate, comment, color):
        body = {
                "firstName": firstName , 
                "lastName" : lastName,
                "address" : address,
                "metroStation": metroStation,
                "phone": phone,
                "rentTime" : rentTime,
                "deliveryDate" : deliveryDate,
                "comment" : comment, 
                "color" : color
                }
        response = StocksApi.create_order(json=body) 
        
        assert response.status_code == 201
        assert "track" in response.json()
