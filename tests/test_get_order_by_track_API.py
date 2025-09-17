from src.stocks_API import StocksApi
from helpers import GenerateCourier

class TestGetOrderByTrack:
    def test_get_order_by_track(self):
        get_order_response = StocksApi.get_order()
        get_order_response_data = get_order_response.json()
        order_track = get_order_response_data["orders"][0]["track"]
        response = StocksApi.get_order_by_track(order_track)
        
        assert response.status_code == 200
        assert "order" in  response.json()

    
    def test_get_order_by_track_without_track_number(self):
        response = StocksApi.get_order_by_track('')
        
        assert response.status_code == 400
        assert response.json() == {
                                "code": 400,
                                "message": "Недостаточно данных для поиска"
                                }
        
    
    def test_get_order_by_track_with_nonexistent_track_number(self):
        track = GenerateCourier.generate_id(self)
        response = StocksApi.get_order_by_track(track['id'])
        
        assert response.status_code == 404
        assert response.json() == {
                                "code": 404,
                                "message": "Заказ не найден"
                                }

