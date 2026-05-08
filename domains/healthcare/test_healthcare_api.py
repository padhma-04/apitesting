import requests

def test_healthcare_patient():

    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1"
    )

    print(response.status_code)
    print(response.text)

    assert response.status_code == 200