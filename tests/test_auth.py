"""Authentication tests: login, logout, invalid credentials."""
import pytest
from playwright.sync_api import expect
from pages.login_page import LoginPage


pytestmark = pytest.mark.auth


class TestLogin:
    def test_login_page_loads(self, page, base_url):
        lp = LoginPage(page, base_url)
        lp.goto()
        expect(page).to_have_title(lambda t: len(t) > 0)
        expect(lp.email_input).to_be_visible()
        expect(lp.password_input).to_be_visible()
        expect(lp.sign_in_button).to_be_visible()

    def test_successful_login(self, page, base_url, credentials):
        lp = LoginPage(page, base_url)
        lp.goto()
        lp.login(credentials["email"], credentials["password"])
        lp.expect_logged_in()

    def test_invalid_email_shows_error(self, page, base_url):
        lp = LoginPage(page, base_url)
        lp.goto()
        lp.login("notanemail@invalid.xyz", "wrongpassword")
        lp.expect_error()

    def test_empty_email_shows_error(self, page, base_url):
        lp = LoginPage(page, base_url)
        lp.goto()
        lp.login("", "somepassword")
        # Either browser validation or server error
        error_visible = (
            lp.error_message.count() > 0
            or page.locator(":invalid").count() > 0
        )
        assert error_visible, "Expected a validation error for empty email"

    def test_empty_password_shows_error(self, page, base_url, credentials):
        lp = LoginPage(page, base_url)
        lp.goto()
        lp.login(credentials["email"], "")
        error_visible = (
            lp.error_message.count() > 0
            or page.locator(":invalid").count() > 0
        )
        assert error_visible, "Expected a validation error for empty password"

    def test_wrong_password_shows_error(self, page, base_url, credentials):
        lp = LoginPage(page, base_url)
        lp.goto()
        lp.login(credentials["email"], "definitely_wrong_pass_12345")
        lp.expect_error()

    def test_redirect_to_login_when_unauthenticated(self, page, base_url):
        page.goto(f"{base_url}/apps", wait_until="networkidle")
        expect(page).to_have_url(lambda url: "signin" in url or "login" in url)


class TestLogout:
    def test_logout(self, auth_page, base_url):
        auth_page.goto(f"{base_url}/apps", wait_until="networkidle")
        # Open account menu
        avatar = auth_page.locator(
            "[class*='avatar'], [class*='user-avatar'], [aria-label*='account' i]"
        ).first
        avatar.click()
        auth_page.get_by_role("menuitem", name="Logout").or_(
            auth_page.get_by_text("Sign out")
        ).first.click()
        expect(auth_page).to_have_url(
            lambda url: "signin" in url or "login" in url, timeout=10_000
        )
