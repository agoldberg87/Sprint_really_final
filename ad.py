import requests
import allure
from requests_toolbelt.multipart.encoder import MultipartEncoder
import data.endpoints as ENDPOINTS
import data.data as data
import helpers

class Ad():
    def __init__(self):
        self.title = helpers.generate_random_string()
        self.description = helpers.generate_random_string()
        self.price = helpers.generate_random_number()
        self.condition = helpers.pick_random_condition(data.list_condition)
        self.category = helpers.pick_random_category(data.list_category)
        self.city = helpers.pick_random_city(data.list_cities)

    @allure.step("Создание объявления")
    def create_ad(self, token, category=None):
        
        category_to_use = category if category is not None else self.category # Добавляем дополнительные условия категоризации для параметризации в тесте на создание объявления
        
        multipart_data = MultipartEncoder(
            fields={
                "name": self.title,
                "category": category_to_use,
                "condition": self.condition,
                "city": self.city,
                "description": self.description,
                "price": str(self.price)
            }
        )
        
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": multipart_data.content_type
        }
        
        response = requests.post(
            ENDPOINTS.CREATE_AD,
            data=multipart_data,
            headers=headers
        )
        
        return response
    
    @allure.step("Редактирование объявления")
    def edit_ad(self, token, ad_id):
        multipart_data = MultipartEncoder(
            fields={
                "name": helpers.generate_random_string(),
                "category": helpers.pick_random_category(data.list_category),
                "condition": helpers.pick_random_condition(data.list_condition),
                "city": helpers.pick_random_city(data.list_cities),
                "description": helpers.generate_random_string(),
                "price": str(helpers.generate_random_number())
            }
        )
        
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": multipart_data.content_type
        }
        
        response = requests.patch(
            ENDPOINTS.EDIT_AD + ad_id,
            data=multipart_data,
            headers=headers
        )
        
        return response
    

    @allure.step("Удаление объявления")
    def delete_ad(self, token, ad_id):
        headers = {
            "Authorization": f"Bearer {token}"
        }
        
        response = requests.delete(
            ENDPOINTS.DELETE_AD + ad_id,
            headers=headers
        )
        
        return response