import random
import string


class GenerateCourier:
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string
    

    def generate_new_courier(self):
        courier = GenerateCourier
        login = courier.generate_random_string(10)
        password = courier.generate_random_string(10)
        first_name = courier.generate_random_string(10)

        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        return payload


    def generate_new_courier_without_password(self):
        courier = GenerateCourier
        login = courier.generate_random_string(10)
        first_name = courier.generate_random_string(10)

        payload =  {
            "login": login,
            "password": "",
            "firstName": first_name
        }
        return payload
    

    def generate_new_courier_without_first_name(self):
        courier = GenerateCourier
        login = courier.generate_random_string(10)
        password = courier.generate_random_string(10)
        payload =  {
            "login": login,
            "password": password,
            "firstName": ""
        }
        return payload
    

    def generate_id(self):
        random_number = "".join(random.choice('0123456789') for i in range(7))
        id = {"id": random_number}
        return id
