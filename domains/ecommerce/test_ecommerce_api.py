import requests

def test_ecommerce_products():

    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/2"
    )

    print(response.status_code)
    print(response.text)

    assert response.status_code == 200