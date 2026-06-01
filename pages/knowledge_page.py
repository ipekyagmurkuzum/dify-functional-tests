from playwright.sync_api import Page, expect
from .base_page import BasePage


class KnowledgePage(BasePage):
    def __init__(self, page: Page, base_url: str):
        super().__init__(page, base_url)
        self.create_button = page.get_by_role("button", name="Create Knowledge")
        self.dataset_cards = page.locator("[class*='dataset-card'], [class*='DatasetCard']")

    def goto(self):
        self.navigate("/datasets")
        self.wait_for_loading_to_finish()

    def click_create(self):
        self.create_button.click()
        self.wait_for_loading_to_finish()

    def fill_name(self, name: str):
        self.page.locator(
            "input[placeholder*='name' i], input[name='name']"
        ).first.fill(name)

    def fill_description(self, description: str):
        desc = self.page.locator("textarea[placeholder*='description' i]")
        if desc.count() > 0:
            desc.first.fill(description)

    def upload_file(self, file_path: str):
        file_input = self.page.locator("input[type='file']").first
        file_input.set_input_files(file_path)
        self.wait_for_loading_to_finish()

    def confirm_create(self):
        self.page.get_by_role("button", name="Save").or_(
            self.page.get_by_role("button", name="Create")
        ).first.click()
        self.wait_for_loading_to_finish()

    def expect_dataset_exists(self, name: str):
        expect(self.page.get_by_text(name)).to_be_visible(timeout=10_000)

    def open_dataset(self, name: str):
        self.page.get_by_text(name).first.click()
        self.wait_for_loading_to_finish()

    def delete_dataset(self, name: str):
        card = self.page.locator(f"[class*='dataset-card']:has-text('{name}'), [class*='card']:has-text('{name}')").first
        card.hover()
        more_btn = card.locator("[class*='more'], [class*='ellipsis'], button[aria-label*='more' i]").first
        more_btn.click()
        self.page.get_by_role("menuitem", name="Delete").click()
        confirm = self.page.get_by_role("button", name="Confirm").or_(
            self.page.get_by_role("button", name="Delete")
        ).first
        confirm.click()
        self.wait_for_loading_to_finish()

    def add_document(self, text_content: str):
        self.page.get_by_role("button", name="Add file").or_(
            self.page.get_by_text("Add document")
        ).first.click()
        self.page.get_by_text("Text").or_(
            self.page.get_by_text("Write text")
        ).first.click()
        text_area = self.page.locator("textarea").first
        text_area.fill(text_content)
        self.page.get_by_role("button", name="Save").or_(
            self.page.get_by_role("button", name="Add")
        ).first.click()
        self.wait_for_loading_to_finish()
