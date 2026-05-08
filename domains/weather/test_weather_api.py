import requests

def test_weather_data():

    response = requests.get(
        "https://jsonplaceholder.typicode.com/comments/1"
    )

    print(response.status_code)
    print(response.text)

    assert response.status_code == 200