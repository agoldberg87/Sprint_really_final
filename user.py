import requests
import allure
import data.endpoints as ENDPOINTS
import helpers

class User():
    def __init__(self):
        self.email = helpers.generate_random_email()
        self.password = helpers.generate_random_string()
        self.submitPassword = self.password

    @allure.step("Регистрируем нового пользователя")
    def sign_up(self, email=None, password=None):
        
        login_pass = []
        if email is not None:
            self.email = email
        if password is not None:
            self.password = password

        body = {
            "email": self.email,
            "password": self.password,
            "submitPassword": self.password
        }

        response = requests.post(
            ENDPOINTS.SIGN_UP,
            json=body
        )

        if response.status_code == 201:
            login_pass.append(self.email)
            login_pass.append(self.password)

        return response, login_pass
    
    @allure.step("Логинимся под новым пользователем")
    def sign_in(self):
        body = {
            "email": self.email,
            "password": self.password
        }

        response = requests.post(
            ENDPOINTS.SIGN_IN,
            json=body
        )

        return response

    @allure.step("Получаем токен")
    def get_token(self):
        response = self.sign_in()
        token_data = response.json().get("token")
        access_token = token_data.get("access_token")

        return access_token