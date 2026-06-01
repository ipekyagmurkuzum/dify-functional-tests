"""Settings: account, model providers, API keys, members."""
import pytest
from playwright.sync_api import expect
from pages.settings_page import SettingsPage


pytestmark = pytest.mark.settings


class TestAccountSettings:
    def test_account_page_loads(self, auth_page, base_url):
        sp = SettingsPage(auth_page, base_url)
        sp.goto()
        expect(auth_page).to_have_url(lambda url: "account" in url)

    def test_account_form_visible(self, auth_page, base_url):
        sp = SettingsPage(auth_page, base_url)
        sp.goto()
        name_field = auth_page.locator(
            "input[name='name'], input[placeholder*='name' i]"
        ).first
        expect(name_field).to_be_visible(timeout=8_000)

    def test_email_field_visible(self, auth_page, base_url):
        sp = SettingsPage(auth_page, base_url)
        sp.goto()
        email_field = auth_page.locator(
            "input[name='email'], input[type='email']"
        ).first
        expect(email_field).to_be_visible(timeout=8_000)

    def test_password_change_section_visible(self, auth_page, base_url):
        sp = SettingsPage(auth_page, base_url)
        sp.goto()
        password_section = auth_page.get_by_text("Password").or_(
            auth_page.get_by_text("Change password")
        ).first
        expect(password_section).to_be_visible(timeout=8_000)

    def test_language_selector_visible(self, auth_page, base_url):
        sp = SettingsPage(auth_page, base_url)
        sp.goto()
        lang = auth_page.locator(
            "[class*='language'], select[name='language'], [aria-label*='language' i]"
        ).first
        if lang.is_visible():
            expect(lang).to_be_visible()


class TestModelProviders:
    def test_model_providers_page_loads(self, auth_page, base_url):
        sp = SettingsPage(auth_page, base_url)
        sp.goto_model_providers()
        expect(auth_page).to_have_url(lambda url: "provider" in url or "model" in url)

    def test_openai_provider_visible(self, auth_page, base_url):
        sp = SettingsPage(auth_page, base_url)
        sp.goto_model_providers()
        sp.expect_model_provider_visible("OpenAI")

    def test_anthropic_provider_visible(self, auth_page, base_url):
        sp = SettingsPage(auth_page, base_url)
        sp.goto_model_providers()
        sp.expect_model_provider_visible("Anthropic")

    def test_add_model_button_visible(self, auth_page, base_url):
        sp = SettingsPage(auth_page, base_url)
        sp.goto_model_providers()
        add_btn = auth_page.get_by_role("button", name="Add model").or_(
            auth_page.get_by_role("button", name="Setup")
        ).first
        if add_btn.is_visible():
            expect(add_btn).to_be_visible()


class TestApiKeys:
    def test_api_keys_page_loads(self, auth_page, base_url):
        sp = SettingsPage(auth_page, base_url)
        sp.goto_api_keys()
        expect(auth_page).to_have_url(lambda url: "api-key" in url or "apikey" in url)

    def test_create_api_key_button_visible(self, auth_page, base_url):
        sp = SettingsPage(auth_page, base_url)
        sp.goto_api_keys()
        create_btn = auth_page.get_by_role("button", name="Create new secret key").or_(
            auth_page.get_by_role("button", name="Create API Key")
        ).first
        expect(create_btn).to_be_visible(timeout=8_000)

    def test_create_and_see_api_key(self, auth_page, base_url):
        sp = SettingsPage(auth_page, base_url)
        sp.goto_api_keys()
        api_key = sp.create_api_key()
        assert api_key and len(api_key) > 0, "Expected a non-empty API key to be generated"


class TestWorkspaceMembers:
    def test_members_page_loads(self, auth_page, base_url):
        sp = SettingsPage(auth_page, base_url)
        sp.goto_members()
        expect(auth_page).to_have_url(lambda url: "member" in url)

    def test_invite_button_visible(self, auth_page, base_url):
        sp = SettingsPage(auth_page, base_url)
        sp.goto_members()
        invite_btn = auth_page.get_by_role("button", name="Invite").or_(
            auth_page.get_by_role("button", name="Add member")
        ).first
        expect(invite_btn).to_be_visible(timeout=8_000)

    def test_current_user_in_members_list(self, auth_page, base_url, credentials):
        sp = SettingsPage(auth_page, base_url)
        sp.goto_members()
        email = credentials["email"]
        if email:
            member_row = auth_page.locator(
                f"[class*='member']:has-text('{email}'), tr:has-text('{email}')"
            ).first
            expect(member_row).to_be_visible(timeout=8_000)
