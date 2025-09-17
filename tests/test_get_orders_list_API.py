from src.stocks_API import StocksApi


class TestGetOrdersList:
    def test_get_order_list(self):
        response = StocksApi.get_orders_list()
        
        assert response.status_code == 200
        assert len(response.json()) > 0
