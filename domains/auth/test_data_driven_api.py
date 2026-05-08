import pandas as pd
import pytest

from utils.api_helper import APIHelper
from config.environment import BASE_URL

def load_test_data():

    df = pd.read_csv("data/test_users.csv")

    return df["user_id"].tolist()

@pytest.mark.parametrize("user_id", load_test_data())

def test_multiple_users(user_id):

    response = APIHelper.get(
        f"{BASE_URL}/users/{user_id}"
    )

    print(response.status_code)
    print(response.text)

    assert response.status_code == 200