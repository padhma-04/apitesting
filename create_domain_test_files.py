import os

# File paths to create
files = {
    "domains/healthcare/test_healthcare_api.py": """
import requests

def test_healthcare_patient():

    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1"
    )

    assert response.status_code == 200
""",

    "domains/ecommerce/test_ecommerce_api.py": """
import requests

def test_ecommerce_products():

    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/2"
    )

    assert response.status_code == 200
""",

    "domains/auth/test_auth_api.py": """
import requests

def test_auth_user():

    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/1"
    )

    assert response.status_code == 200
""",

    "domains/weather/test_weather_api.py": """
import requests

def test_weather_data():

    response = requests.get(
        "https://jsonplaceholder.typicode.com/comments/1"
    )

    assert response.status_code == 200
""",

    "domains/education/test_education_api.py": """
import requests

def test_education_course():

    response = requests.get(
        "https://jsonplaceholder.typicode.com/albums/1"
    )

    assert response.status_code == 200
""",

    "domains/social_media/test_social_media_api.py": """
import requests

def test_social_media_post():

    response = requests.get(
        "https://jsonplaceholder.typicode.com/todos/1"
    )

    assert response.status_code == 200
"""
}

# Create files and write content
for file_path, content in files.items():
    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    with open(file_path, "w") as file:
        file.write(content.strip())

print("All domain test files created successfully!")