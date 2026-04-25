import pytest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import user

@pytest.fixture
def registered_user():
    user_instance = user.User()
    response, login_pass = user_instance.sign_up()

    return user_instance, response, login_pass

@pytest.fixture
def unregistered_user():
    return user.User()