import requests

API = "http://localhost:8000"


def analyze(food, medications):

    response = requests.post(

        f"{API}/analyze",

        json={

            "food": food,

            "medications": medications

        },

        timeout=60

    )

    response.raise_for_status()

    return response.json()