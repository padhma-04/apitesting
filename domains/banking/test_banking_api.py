from utils.api_helper import APIHelper
from config.environment import BASE_URL

def test_get_user():

    response = APIHelper.get(f"{BASE_URL}/users/1")

    print(response.status_code)
    print(response.text)

    assert response.status_code == 200