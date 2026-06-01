from playwright.sync_api import Page, expect
from .base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page: Page, base_url: str):
        super().__init__(page, base_url)
        self.email_input = page.locator(
            "input[name='email'], input[type='email'], input[placeholder*='mail' i]"
        ).first
        self.password_input = page.locator("input[type='password']").first
        self.sign_in_button = page.get_by_role("button", name="Sign in")
        self.sign_up_link = page.get_by_role("link", name="Sign up")
        self.error_message = page.locator(
            "[class*='error'], [class*='alert-danger'], [role='alert']"
        )

    def goto(self):
        self.navigate("/signin")

    def login(self, email: str, password: str):
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.sign_in_button.click()

    def expect_logged_in(self):
        expect(self.page).to_have_url(f"{self.base_url}/apps", timeout=15_000)

    def expect_error(self):
        expect(self.error_message.first).to_be_visible(timeout=5_000)
