from playwright.sync_api import Playwright, APIRequestContext
import pytest
from typing import Generator
from logging import info, error, debug, warning
import json

@pytest.fixture(scope="session")
def api_request_context(
    playwright: Playwright
) -> Generator[APIRequestContext, None, None]:

    heads = {
        "Content-Type": "application/json"
    }
    data = {
        "username" : "admin",
        "password" : "password123"
    }

    request_context = playwright.request.new_context(
        base_url="https://restful-booker.herokuapp.com",
        extra_http_headers=heads
    )

    response = request_context.post("/auth", data=data)

    info(f"token: {response.json().get("token")}")
    token = response.json().get("token")
    request_context.dispose()

    state = {
        "cookies": [
            {
                "name": "token",
                "value": token,
                "domain": "://herokuapp.com",
                "path": "/",
                "expires": -1,
                "httpOnly": False,
                "secure": True,
                "sameSite": "Lax"
            }
        ],
        "origins": []
    }

    with open("booker_auth.json", "w") as f:
        json.dump(state, f)

    # Reuse booker_auth.json in any future context or test
    authed_context = playwright.request.new_context(
        base_url="https://restful-booker.herokuapp.com",
        storage_state="booker_auth.json"
    )

    response = authed_context.get("/booking")
    info(f"\n**** Booking info retrieval status: {response.status}\n")
    info(f"\nThe response body: {response.json()}\n")
    authed_context.dispose()

def test_check_request_context(api_request_context):
    pass

def test_exceptions():
    def func():
        raise ValueError("error value 123 in the message")
    with pytest.raises(ValueError, match=r'.* 123 .*'):
        func()