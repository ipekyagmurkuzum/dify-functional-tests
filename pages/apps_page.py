from playwright.sync_api import Page, expect
from .base_page import BasePage


class AppsPage(BasePage):
    def __init__(self, page: Page, base_url: str):
        super().__init__(page, base_url)
        self.create_app_button = page.get_by_role("button", name="Create App")
        self.app_cards = page.locator("[class*='app-card'], [class*='AppCard']")
        self.search_input = page.locator(
            "input[placeholder*='search' i], input[type='search']"
        )

    def goto(self):
        self.navigate("/apps")
        self.wait_for_loading_to_finish()

    def click_create_app(self):
        self.create_app_button.click()
        self.page.wait_for_timeout(500)

    def select_app_type(self, app_type: str):
        """app_type: 'Chatbot', 'Agent', 'Workflow', 'Chat Flow'"""
        self.page.get_by_text(app_type, exact=True).first.click()

    def fill_app_name(self, name: str):
        name_input = self.page.locator(
            "input[placeholder*='app name' i], input[name='name'], input[placeholder*='name' i]"
        ).first
        name_input.fill(name)

    def fill_app_description(self, description: str):
        desc_input = self.page.locator(
            "textarea[placeholder*='description' i], textarea[name='description']"
        )
        if desc_input.count() > 0:
            desc_input.first.fill(description)

    def confirm_create(self):
        self.page.get_by_role("button", name="Create").click()
        self.wait_for_loading_to_finish()

    def expect_app_exists(self, name: str):
        expect(self.page.get_by_text(name)).to_be_visible(timeout=10_000)

    def open_app(self, name: str):
        self.page.get_by_text(name).first.click()
        self.wait_for_loading_to_finish()

    def delete_app(self, name: str):
        card = self.page.locator(f"[class*='app-card']:has-text('{name}')").first
        card.hover()
        more_btn = card.get_by_role("button", name="More").or_(
            card.locator("[class*='more'], [class*='ellipsis']")
        ).first
        more_btn.click()
        self.page.get_by_role("menuitem", name="Delete").click()
        self.page.get_by_role("button", name="Confirm").click()
        self.wait_for_loading_to_finish()

    def duplicate_app(self, name: str):
        card = self.page.locator(f"[class*='app-card']:has-text('{name}')").first
        card.hover()
        more_btn = card.locator("[class*='more'], [class*='ellipsis']").first
        more_btn.click()
        self.page.get_by_role("menuitem", name="Duplicate").click()
        self.wait_for_loading_to_finish()

    def search_app(self, query: str):
        self.search_input.fill(query)
        self.page.wait_for_timeout(500)
