import requests

def test_social_media_post():

    response = requests.get(
        "https://jsonplaceholder.typicode.com/todos/1"
    )

    print(response.status_code)
    print(response.text)

    assert response.status_code == 200