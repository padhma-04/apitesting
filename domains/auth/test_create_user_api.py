from utils.api_helper import APIHelper
from payloads.user_payload import create_user_payload

def test_create_user():

    response = APIHelper.post(
        "https://jsonplaceholder.typicode.com/users",
        payload=create_user_payload
    )

    print(response.status_code)
    print(response.text)

    assert response.status_code == 201