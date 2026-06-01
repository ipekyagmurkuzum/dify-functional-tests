import os
import pytest
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page

load_dotenv()

BASE_URL = os.getenv("BASE_URL", "https://dify-nd.sadc-llm.dev.huawei.com")
LOGIN_EMAIL = os.getenv("LOGIN_EMAIL", "")
LOGIN_PASSWORD = os.getenv("LOGIN_PASSWORD", "")


def pytest_configure(config):
    os.makedirs("reports", exist_ok=True)


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "ignore_https_errors": True,
        "viewport": {"width": 1440, "height": 900},
    }


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture(scope="session")
def credentials():
    return {"email": LOGIN_EMAIL, "password": LOGIN_PASSWORD}


@pytest.fixture(scope="session")
def authenticated_context(browser: Browser, base_url, credentials):
    """Creates a single authenticated browser context reused across the session."""
    context = browser.new_context(
        ignore_https_errors=True,
        viewport={"width": 1440, "height": 900},
    )
    page = context.new_page()
    _do_login(page, base_url, credentials)
    yield context
    context.close()


@pytest.fixture
def auth_page(authenticated_context: BrowserContext):
    """Provides a new page in the authenticated context."""
    page = authenticated_context.new_page()
    yield page
    page.close()


@pytest.fixture
def page(browser: Browser):
    """Unauthenticated page for auth tests."""
    context = browser.new_context(ignore_https_errors=True)
    page = context.new_page()
    yield page
    context.close()


def _do_login(page: Page, base_url: str, credentials: dict):
    page.goto(f"{base_url}/signin", wait_until="networkidle")

    email_sel = "input[name='email'], input[type='email'], input[placeholder*='mail' i]"
    password_sel = "input[name='password'], input[type='password']"

    page.locator(email_sel).first.fill(credentials["email"])
    page.locator(password_sel).first.fill(credentials["password"])
    page.get_by_role("button", name="Sign in").click()

    page.wait_for_url(f"{base_url}/apps", timeout=15_000)
