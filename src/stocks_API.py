import requests
import allure
from data import Endpoint

class StocksApi:
    @allure.step("Create courier")
    def create_courier(*args, **kwargs):
        return requests.post(Endpoint.CREATE_COURIER, **kwargs)

    @allure.step("Login as a courier")
    def courier_login(*args, **kwargs):
        return requests.post(Endpoint.COURIER_LOGIN, **kwargs)
    
    @allure.step("Create order")
    def create_order(*args, **kwargs):
        return requests.post(Endpoint.CREATE_ORDER, **kwargs)

    @allure.step("Get orders list")
    def get_orders_list(*args):
        return requests.get(Endpoint.GET_ORDERS_LIST)
    
    @allure.step("Delete courier")
    def delete_courier(courier_id):
        return requests.delete(f'{Endpoint.DELETE_COURIER}/{courier_id}')
    
    @allure.step("Get order")
    def get_order():
        return requests.get(Endpoint.GET_ORDER)
    
    @allure.step("Accept order")
    def accept_order(order_id, courier_id):
        return requests.put(f'{Endpoint.ACCEPT_ORDER}/{order_id}?courierId={courier_id}')
    
    @allure.step("Get order by track")
    def get_order_by_track(track):
        return requests.get(f'{Endpoint.GET_ORDER_BY_TRACK}?t={track}')
