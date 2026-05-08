import requests

def test_education_course():

    response = requests.get(
        "https://jsonplaceholder.typicode.com/albums/1"
    )

    assert response.status_code == 200