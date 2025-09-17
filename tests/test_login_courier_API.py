from data import ExistingUser
from src.stocks_API import StocksApi
from helpers import GenerateCourier

class TestCourierLogin:
    def test_successful_courier_login(self):
        body = ExistingUser.existing_user
        response = StocksApi.courier_login(json=body)
        
        assert "id" in response.json()

    
    def test_courier_login_without_login(self):
        body = ExistingUser.courier_without_login
        response = StocksApi.courier_login(json=body)
        
        assert response.status_code == 400
        assert response.json() == {
                                "code": 400,
                                "message": "Недостаточно данных для входа"
                                }

   
    def test_courier_login_without_password(self):
        body = ExistingUser.courier_without_password
        response = StocksApi.courier_login(json=body)
        
        assert response.status_code == 400
        assert response.json() == {
                                "code": 400,
                                "message": "Недостаточно данных для входа"
                                }
    
    
    def test_courier_login_incorrect_login(self):
        body = ExistingUser.incorrect_login
        response = StocksApi.courier_login(json=body)
        
        assert response.status_code == 404
        assert response.json() == {
                                "code": 404,
                                "message": "Учетная запись не найдена"
                                }
    
    
    def test_courier_login_incorrect_password(self):
        body = ExistingUser.incorrect_password
        response = StocksApi.courier_login(json=body)
        
        assert response.status_code == 404
        assert response.json() == {
                                "code": 404,
                                "message": "Учетная запись не найдена"
                                }

    
    def test_courier_login_nonexistent_courier(self):
        body = GenerateCourier.generate_new_courier(self)
        response = StocksApi.courier_login(json=body)
        
        assert response.status_code == 404
        assert response.json() == {
                                "code": 404,
                                "message": "Учетная запись не найдена"
                                }