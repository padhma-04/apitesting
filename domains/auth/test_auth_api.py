import requests

def test_auth_user():

    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/1"
    )

    print(response.status_code)
    print(response.text)

    assert response.status_code == 200