from playwright.sync_api import Playwright, Page, APIRequestContext, expect
import pytest
from typing import Generator
from logging import info, debug, error, warning

# There two ways of using authentication in request contexts
# 1 - via a returned authentication cookie
# 2 - via a returned authentication token
"""
Very Important --

if authentication cookie is returned

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    # --- STEP 1: Authenticate and save state to a file ---
    auth_context = p.request.new_context(base_url="https://example-cookie-api.com")
    auth_context.post("/login", data={"username": "admin", "password": "password123"})
    
    # Save cookies to auth.json
    auth_context.storage_state(path="auth.json")
    auth_context.dispose()

    # --- STEP 2: Reuse the saved state in a new context ---
    reused_context = p.request.new_context(
        base_url="https://example-cookie-api.com",
        storage_state="auth.json"
    )
    
    # Subsequent requests automatically include the saved auth cookies
    response = reused_context.get("/protected-resource")
    print(response.status)
    reused_context.dispose()

"""
# ----------------------

"""
In the below case an authentication token is returned by the server instead of
authentication cookie
"""
@pytest.fixture(scope="session")
def api_request_context(
    playwright: Playwright
)-> Generator[APIRequestContext, None, None]:
    headers = {
        'Content-Type': 'application/json'
    }
    data = {
        "username": "admin",
        "password": "password123"
    }

    request_context = playwright.request.new_context(
        base_url="https://restful-booker.herokuapp.com",
        extra_http_headers=headers
    )

    response = request_context.post("/auth", data=data)

    info(f"{response.status:}\n")
    info(f"{response.json():}\n")
    info(f"auth token: {response.json().get("token")}")
    yield
    request_context.dispose()

def test_login(api_request_context):
    info("The authentication is successful!")


"""
import json
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    # 1. Get the token from /auth
    api_context = p.request.new_context(base_url="https://herokuapp.com")
    response = api_context.post("/auth", data={"username": "admin", "password": "password123"})
    token = response.json().get("token")
    api_context.dispose()

    # 2. Save it in Playwright's storage_state cookie format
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

    # 3. Reuse booker_auth.json in any future context or test
    authed_context = p.request.new_context(
        base_url="https://herokuapp.com",
        storage_state="booker_auth.json"
    )

    # Now authenticated requests like DELETE or PUT work automatically
    del_response = authed_context.delete("/booking/1")
    print("Delete status:", del_response.status)
    authed_context.dispose()
"""
