import allure
from ad import Ad

import pytest
import data.data as data

class TestAd():
    @allure.title("Создание объявления")
    @pytest.mark.parametrize("category", data.list_category)
    def test_create_ad(self, registered_user, category):
        user, response, login_pass = registered_user

        access_token = user.get_token()
        
        ad_instance = Ad()
        response = ad_instance.create_ad(access_token, category)
        assert response.status_code == 201, "Объявление не создалось"

    
    @allure.title("Редактирование объявления")
    def test_edit_ad(self, registered_user):
        user, response, login_pass = registered_user
        
        access_token = user.get_token()

        ad_instance = Ad()
        response = ad_instance.create_ad(access_token)

        ad_id = str(response.json().get("id"))
        response = ad_instance.edit_ad(access_token, ad_id)
        assert response.status_code == 200, "Объявление не отредактировалось"


    @allure.title("Редактирование объявления с невалидным токеном")
    def test_edit_ad_with_invalid_token(self, registered_user):
        user, response, login_pass = registered_user

        access_token = user.get_token()

        ad_instance = Ad()
        response = ad_instance.create_ad(access_token)
        ad_id = str(response.json().get("id"))
        
        invalid_token = access_token + "invalid"
        
        ad_instance = Ad()
        response = ad_instance.edit_ad(invalid_token, ad_id)
        assert response.status_code == 401, "Объявление отредактировалось с невалидным токеном"


    @allure.title("Удаление объявления")
    def test_delete_ad(self, registered_user):
        user, response, login_pass = registered_user

        access_token = user.get_token()

        ad_instance = Ad()
        response = ad_instance.create_ad(access_token)

        ad_id = str(response.json().get("id"))
        response = ad_instance.delete_ad(access_token, ad_id)
        assert response.status_code == 200, "Объявление не удалилось"