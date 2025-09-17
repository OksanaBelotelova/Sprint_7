from data import ExistingUser
from helpers import GenerateCourier
from src.stocks_API import StocksApi

class TestCreateCourier:

    def test_create_new_courier(self):
        body = GenerateCourier.generate_new_courier(self)
        response = StocksApi.create_courier(json=body)
        
        assert response.status_code == 201
        assert response.json() == {"ok": True}

    
    def test_create_two_identical_couriers(self):
        body = GenerateCourier.generate_new_courier(self)
        StocksApi.create_courier(json=body)
        response =  StocksApi.create_courier(json=body)
        
        assert response.status_code == 409
        assert response.json() == {
                                "code": 409,
                                "message": "Этот логин уже используется. Попробуйте другой."
                             }
        
    
    def test_create_courier_without_login(self):
        body = ExistingUser.courier_without_login
        response = StocksApi.create_courier(json=body)
        
        assert response.status_code == 400
        assert response.json() == {
                                "code": 400,
                                "message": "Недостаточно данных для создания учетной записи"
                                }
    
   
    def test_create_courier_without_password(self):
        body = GenerateCourier.generate_new_courier_without_password(self)
        response = StocksApi.create_courier(json=body)
        
        assert response.status_code == 400
        assert response.json() == {
                                "code": 400,
                                "message": "Недостаточно данных для создания учетной записи"
                                }
        
    
    def test_create_courier_without_first_name(self):
        body = GenerateCourier.generate_new_courier_without_first_name(self)
        response = StocksApi.create_courier(json=body)
        
        assert response.status_code == 201
        assert response.json() == {"ok": True}

    
    def test_create_courier_with_already_exist_login(self):
        body = ExistingUser.existing_login
        response = StocksApi.create_courier(json=body)
        
        assert response.status_code == 409
        assert response.json() == {
                                "code": 409,
                                "message": "Этот логин уже используется. Попробуйте другой."
                             }