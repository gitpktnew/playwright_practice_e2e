import pytest
import requests
from playwright.sync_api import Browser
# from tests.config import TestConfig, config


@pytest.fixture(scope="session")
def app_config() -> TestConfig:
    """Provides immutable global test settings across the entire test session."""
    return config

# ============================================
# Very Important: Reuse authentication state across tests without sacrificing test isolation

@pytest.fixture(scope="session")  # Change to "module" or "class" if needed
def auth_state_file(browser: Browser, tmp_path_factory, app_config):
    # Create a temporary path so the auth file cleans up after the run
    state_path = tmp_path_factory.mktemp("auth") / "state.json"

    # Open a temporary context just to perform the login
    context = browser.new_context()
    page = context.new_page()
    
    page.goto(app_config.base_url)
    page.get_by_label("Username").fill("test_user")
    page.get_by_label("Password").fill("secret_password")
    page.get_by_role("button", name="Sign in").click()
    
    # Wait for login to finish (e.g., redirect or dashboard element visible)
    page.wait_for_url("**/dashboard")

    # Save cookies & localStorage to the JSON file, then close
    context.storage_state(path=state_path)
    context.close()

    return str(state_path)

# the below defined fixture "browser_context_args" is automatically invoked by
# the default Page fixture. Here it's a custome "browser_context_args" fixture
# that overrides the default "browser_context_args". So need to be careful.

# @pytest.fixture
# def browser_context_args(browser_context_args, auth_state_file):
#     return {
#         **browser_context_args,
#         "storage_state": auth_state_file,
#     }

# ==========================================================
# For persistent HTTP sessions

@pytest.fixture(scope="session")
def api_session(app_config: TestConfig) -> requests.Session:
    """Reusable HTTP session pre-configured with shared headers."""
    session = requests.Session()
    session.headers.update({"Accept": "application/json"})
    yield session
    session.close()


