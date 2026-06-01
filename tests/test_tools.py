"""Tools and plugins tests: built-in tools and custom tool creation."""
import pytest
from playwright.sync_api import expect
from pages.tools_page import ToolsPage


pytestmark = pytest.mark.tools

CUSTOM_TOOL_NAME = "Test Custom Tool Auto"
SAMPLE_OPENAPI_SCHEMA = """{
  "openapi": "3.0.0",
  "info": {
    "title": "Test Tool",
    "version": "1.0.0"
  },
  "paths": {
    "/hello": {
      "get": {
        "operationId": "sayHello",
        "summary": "Say hello",
        "responses": {
          "200": {
            "description": "OK"
          }
        }
      }
    }
  }
}"""


class TestToolsListing:
    def test_tools_page_loads(self, auth_page, base_url):
        tp = ToolsPage(auth_page, base_url)
        tp.goto()
        expect(auth_page).to_have_url(f"{base_url}/tools")

    def test_builtin_tools_visible(self, auth_page, base_url):
        tp = ToolsPage(auth_page, base_url)
        tp.goto()
        tool_cards = auth_page.locator(
            "[class*='tool-card'], [class*='plugin-card'], [class*='ToolCard']"
        )
        expect(tool_cards.first).to_be_visible(timeout=10_000)

    def test_custom_tools_tab_exists(self, auth_page, base_url):
        tp = ToolsPage(auth_page, base_url)
        tp.goto()
        custom_tab = auth_page.get_by_role("tab", name="Custom").or_(
            auth_page.get_by_text("Custom tool")
        ).first
        expect(custom_tab).to_be_visible(timeout=8_000)

    def test_search_builtin_tools(self, auth_page, base_url):
        tp = ToolsPage(auth_page, base_url)
        tp.goto()
        tp.search_builtin_tool("search")
        auth_page.wait_for_timeout(500)
        tp.search_builtin_tool("")


class TestCustomToolCreation:
    def test_navigate_to_custom_tools(self, auth_page, base_url):
        tp = ToolsPage(auth_page, base_url)
        tp.goto()
        tp.go_to_custom_tools()
        create_btn = auth_page.get_by_role("button", name="Create custom tool").or_(
            auth_page.get_by_role("button", name="Create Tool")
        ).first
        expect(create_btn).to_be_visible(timeout=8_000)

    def test_create_custom_tool_modal_opens(self, auth_page, base_url):
        tp = ToolsPage(auth_page, base_url)
        tp.goto()
        tp.go_to_custom_tools()
        tp.click_create_tool()
        modal = auth_page.locator("[role='dialog'], [class*='modal']").first
        expect(modal).to_be_visible(timeout=5_000)

    def test_create_custom_tool_with_schema(self, auth_page, base_url):
        tp = ToolsPage(auth_page, base_url)
        tp.goto()
        tp.go_to_custom_tools()
        tp.click_create_tool()
        tp.fill_tool_name(CUSTOM_TOOL_NAME)
        tp.fill_schema(SAMPLE_OPENAPI_SCHEMA)
        tp.save_tool()
        tp.goto()
        tp.go_to_custom_tools()
        tp.expect_tool_exists(CUSTOM_TOOL_NAME)

    def test_custom_tool_edit(self, auth_page, base_url):
        tp = ToolsPage(auth_page, base_url)
        tp.goto()
        tp.go_to_custom_tools()
        tool_card = auth_page.locator(
            f"[class*='tool-card']:has-text('{CUSTOM_TOOL_NAME}')"
        ).first
        edit_btn = tool_card.get_by_role("button", name="Edit").or_(
            tool_card.locator("[class*='edit']")
        ).first
        if edit_btn.is_visible():
            edit_btn.click()
            auth_page.wait_for_timeout(500)
            tp.close_modal_if_open()

    def test_delete_custom_tool(self, auth_page, base_url):
        tp = ToolsPage(auth_page, base_url)
        tp.goto()
        tp.go_to_custom_tools()
        tool_card = auth_page.locator(
            f"[class*='tool-card']:has-text('{CUSTOM_TOOL_NAME}')"
        ).first
        tool_card.hover()
        delete_btn = tool_card.get_by_role("button", name="Delete").or_(
            tool_card.locator("[class*='delete']")
        ).first
        if delete_btn.is_visible():
            delete_btn.click()
            confirm = auth_page.get_by_role("button", name="Confirm").or_(
                auth_page.get_by_role("button", name="Delete")
            ).first
            confirm.click()
            tp.wait_for_loading_to_finish()
            expect(auth_page.get_by_text(CUSTOM_TOOL_NAME)).not_to_be_visible(timeout=8_000)


class TestBuiltinTools:
    def test_google_search_tool_visible(self, auth_page, base_url):
        tp = ToolsPage(auth_page, base_url)
        tp.goto()
        google_tool = auth_page.get_by_text("Google Search").or_(
            auth_page.get_by_text("Google")
        ).first
        if not google_tool.is_visible():
            tp.search_builtin_tool("Google")
        expect(google_tool).to_be_visible(timeout=8_000)

    def test_wikipedia_tool_visible(self, auth_page, base_url):
        tp = ToolsPage(auth_page, base_url)
        tp.goto()
        wiki_tool = auth_page.get_by_text("Wikipedia").first
        if not wiki_tool.is_visible():
            tp.search_builtin_tool("Wikipedia")
        expect(wiki_tool).to_be_visible(timeout=8_000)
