import pytest
from helpers import GenerateCourier
from src.stocks_API import StocksApi


class TestDeleteCourier:
    def test_successful_delete_courier(self):
        body = GenerateCourier.generate_new_courier(self)
        StocksApi.create_courier(json=body)
        response_get_courier_data = StocksApi.courier_login(json=body)
        courier_id = response_get_courier_data.json()
        delete_courier_response = StocksApi.delete_courier(courier_id['id'])
        
        assert delete_courier_response.status_code == 200
        assert delete_courier_response.json() == {"ok": True}
    
    
    @pytest.mark.xfail(reason='response_two.status_code == 400 this a bug')
    def test_delete_courier_without_id(self):
        response = StocksApi.delete_courier('')
       
        #здесь баг, в postman  и в тестах  актуальный результат { "code": 404, "message": "Not Found."}
        assert response.status_code == 400
        assert response.json() == {
                                "code": 400,
                                "message":  "Недостаточно данных для удаления курьера"
                                }

    
    def test_delete_courier_with_nonexistent_id(self):
        courier_id = GenerateCourier.generate_id(self)
        response = StocksApi.delete_courier(courier_id['id'])
        
        assert response.status_code == 404
        assert response.json() == {
                            "code": 404,
                            "message": "Курьера с таким id нет."
                            }