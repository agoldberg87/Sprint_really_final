import allure
import data.endpoints as endpoints

class TestSignUp():
    @allure.title("Регистрация нового пользователя")
    def test_sign_up(self, unregistered_user):
        user = unregistered_user

        response, login_pass = user.sign_up()
        assert response.status_code == 201, "Пользователь не зарегистрировался"
        assert login_pass[0] is not None, "Логин не должен быть None"
        assert login_pass[1] is not None, "Пароль не должен быть None"


    @allure.title("Регистрация нового пользователя с уже зарегистрированным логином")
    def test_sign_up_with_existing_login(self, registered_user):
        user, response, login_pass = registered_user
        response, login_pass = user.sign_up(email=login_pass[0])

        assert response.status_code == 400, "Пользователь зарегистрировался с уже существующим логином"


    @allure.title("Авторизация пользователя")
    def test_sign_in(self, registered_user):
        user, response, login_pass = registered_user

        response = user.sign_in()

        assert response.status_code == 201, "Пользователь не авторизовался"