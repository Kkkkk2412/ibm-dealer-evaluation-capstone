
import os
import requests
from dotenv import load_dotenv
from urllib.parse import quote

load_dotenv()

backend_url = os.getenv(
    "backend_url", default="http://localhost:3030"
).rstrip("/") + "/"

sentiment_analyzer_url = os.getenv(
    "sentiment_analyzer_url", default="http://localhost:5000/"
)


def get_request(endpoint, **kwargs):
    try:
        response = requests.get(
            backend_url + endpoint.lstrip("/"),
            params=kwargs,
            timeout=10
        )
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print("Backend GET error:", error)
        return None


def analyze_review_sentiments(text):
    try:
        request_url = sentiment_analyzer_url + "analyze/" + quote(text)
        response = requests.get(request_url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print("Sentiment API error:", error)
        return None


def post_review(data_dict):
    try:
        response = requests.post(
            backend_url + "insert_review",
            json=data_dict,
            timeout=10
        )

        print("POST URL:", response.url)
        print("POST DATA:", data_dict)
        print("NODE STATUS:", response.status_code)
        print("NODE RESPONSE:", response.text)

        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        print("Backend POST error:", error)
        return None
