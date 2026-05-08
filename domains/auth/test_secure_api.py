from utils.api_helper import APIHelper
from config.auth_token import HEADERS
from config.environment import BASE_URL

def test_secure_user():

    response = APIHelper.get(
        f"{BASE_URL}/users/1",
        headers=HEADERS
    )

    print(response.status_code)
    print(response.text)

    assert response.status_code == 200