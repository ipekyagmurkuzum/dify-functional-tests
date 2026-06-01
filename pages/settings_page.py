from playwright.sync_api import Page, expect
from .base_page import BasePage


class SettingsPage(BasePage):
    def __init__(self, page: Page, base_url: str):
        super().__init__(page, base_url)

    def goto(self):
        self.navigate("/account")
        self.wait_for_loading_to_finish()

    def goto_model_providers(self):
        self.navigate("/account/provider")
        self.wait_for_loading_to_finish()

    def goto_api_keys(self):
        self.navigate("/account/api-key")
        self.wait_for_loading_to_finish()

    def goto_members(self):
        self.navigate("/account/members")
        self.wait_for_loading_to_finish()

    def update_account_name(self, name: str):
        name_field = self.page.locator(
            "input[name='name'], input[placeholder*='name' i]"
        ).first
        name_field.triple_click()
        name_field.fill(name)
        self.page.get_by_role("button", name="Save").first.click()
        self.wait_for_loading_to_finish()

    def change_interface_language(self, language: str):
        lang_selector = self.page.locator(
            "[class*='language-select'], select[name='language']"
        ).first
        lang_selector.click()
        self.page.get_by_text(language, exact=True).first.click()

    def create_api_key(self):
        self.page.get_by_role("button", name="Create new secret key").or_(
            self.page.get_by_role("button", name="Create API Key")
        ).first.click()
        self.wait_for_loading_to_finish()
        api_key = self.page.locator(
            "input[readonly], [class*='api-key']"
        ).first.input_value()
        self.page.get_by_role("button", name="Done").or_(
            self.page.get_by_role("button", name="Close")
        ).first.click()
        return api_key

    def revoke_api_key(self, key_prefix: str):
        row = self.page.locator(f"tr:has-text('{key_prefix}')").first
        row.get_by_role("button", name="Revoke").click()
        self.page.get_by_role("button", name="Confirm").click()
        self.wait_for_loading_to_finish()

    def expect_model_provider_visible(self, provider_name: str):
        expect(self.page.get_by_text(provider_name)).to_be_visible(timeout=8_000)
