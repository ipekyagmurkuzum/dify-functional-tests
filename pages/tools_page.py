from playwright.sync_api import Page, expect
from .base_page import BasePage


class ToolsPage(BasePage):
    def __init__(self, page: Page, base_url: str):
        super().__init__(page, base_url)
        self.custom_tools_tab = page.get_by_role("tab", name="Custom").or_(
            page.get_by_text("Custom")
        ).first
        self.create_tool_button = page.get_by_role("button", name="Create custom tool").or_(
            page.get_by_role("button", name="Create Tool")
        ).first

    def goto(self):
        self.navigate("/tools")
        self.wait_for_loading_to_finish()

    def go_to_custom_tools(self):
        self.custom_tools_tab.click()
        self.wait_for_loading_to_finish()

    def click_create_tool(self):
        self.create_tool_button.click()
        self.page.wait_for_timeout(500)

    def fill_tool_name(self, name: str):
        self.page.locator(
            "input[placeholder*='tool name' i], input[name='name'], input[placeholder*='name' i]"
        ).first.fill(name)

    def fill_schema(self, schema: str):
        editor = self.page.locator(
            "[class*='editor'], [class*='code-editor'], textarea[placeholder*='schema' i]"
        ).first
        editor.fill(schema)

    def save_tool(self):
        self.page.get_by_role("button", name="Save").or_(
            self.page.get_by_role("button", name="Confirm")
        ).first.click()
        self.wait_for_loading_to_finish()

    def expect_tool_exists(self, name: str):
        expect(self.page.get_by_text(name)).to_be_visible(timeout=10_000)

    def search_builtin_tool(self, query: str):
        search = self.page.locator(
            "input[placeholder*='search' i], input[type='search']"
        ).first
        search.fill(query)
        self.page.wait_for_timeout(500)

    def enable_builtin_tool(self, tool_name: str):
        tool_card = self.page.locator(f"[class*='tool-card']:has-text('{tool_name}')").first
        toggle = tool_card.locator("button[role='switch'], input[type='checkbox']").first
        if not toggle.is_checked():
            toggle.click()
        self.wait_for_loading_to_finish()
