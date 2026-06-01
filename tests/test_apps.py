"""App creation, management, and studio tests."""
import pytest
from playwright.sync_api import expect
from pages.apps_page import AppsPage


pytestmark = pytest.mark.apps

CHATBOT_NAME = "Test Chatbot Auto"
AGENT_NAME = "Test Agent Auto"
WORKFLOW_NAME = "Test Workflow Auto"
CHATFLOW_NAME = "Test ChatFlow Auto"


class TestAppsListing:
    def test_apps_page_loads(self, auth_page, base_url):
        ap = AppsPage(auth_page, base_url)
        ap.goto()
        expect(auth_page).to_have_url(f"{base_url}/apps")

    def test_create_app_button_visible(self, auth_page, base_url):
        ap = AppsPage(auth_page, base_url)
        ap.goto()
        expect(ap.create_app_button).to_be_visible()

    def test_search_apps(self, auth_page, base_url):
        ap = AppsPage(auth_page, base_url)
        ap.goto()
        if ap.search_input.count() > 0:
            ap.search_app("test")
            auth_page.wait_for_timeout(500)
            ap.search_app("")


class TestChatbotCreation:
    def test_create_chatbot(self, auth_page, base_url):
        ap = AppsPage(auth_page, base_url)
        ap.goto()
        ap.click_create_app()
        ap.select_app_type("Chatbot")
        ap.fill_app_name(CHATBOT_NAME)
        ap.fill_app_description("Automated test chatbot")
        ap.confirm_create()
        # Should land in the app editor
        expect(auth_page).not_to_have_url(f"{base_url}/apps", timeout=10_000)

    def test_chatbot_editor_has_basic_elements(self, auth_page, base_url):
        ap = AppsPage(auth_page, base_url)
        ap.goto()
        ap.open_app(CHATBOT_NAME)
        # Prompt / instruction area should be present
        prompt_area = auth_page.locator(
            "textarea[placeholder*='prompt' i], textarea[placeholder*='instruction' i], "
            "[class*='prompt-editor'], [class*='instruction']"
        )
        expect(prompt_area.first).to_be_visible(timeout=10_000)

    def test_chatbot_publish(self, auth_page, base_url):
        ap = AppsPage(auth_page, base_url)
        ap.goto()
        ap.open_app(CHATBOT_NAME)
        publish_btn = auth_page.get_by_role("button", name="Publish").or_(
            auth_page.get_by_role("button", name="Deploy")
        ).first
        if publish_btn.count() > 0:
            publish_btn.click()
            auth_page.wait_for_timeout(1_000)


class TestAgentCreation:
    def test_create_agent(self, auth_page, base_url):
        ap = AppsPage(auth_page, base_url)
        ap.goto()
        ap.click_create_app()
        ap.select_app_type("Agent")
        ap.fill_app_name(AGENT_NAME)
        ap.fill_app_description("Automated test agent")
        ap.confirm_create()
        expect(auth_page).not_to_have_url(f"{base_url}/apps", timeout=10_000)

    def test_agent_has_tools_section(self, auth_page, base_url):
        ap = AppsPage(auth_page, base_url)
        ap.goto()
        ap.open_app(AGENT_NAME)
        tools_section = auth_page.get_by_text("Tools").or_(
            auth_page.locator("[class*='tools-section'], [class*='tool-list']")
        ).first
        expect(tools_section).to_be_visible(timeout=10_000)

    def test_agent_add_tool(self, auth_page, base_url):
        ap = AppsPage(auth_page, base_url)
        ap.goto()
        ap.open_app(AGENT_NAME)
        add_tool_btn = auth_page.get_by_role("button", name="Add tool").or_(
            auth_page.get_by_text("+ Add")
        ).first
        if add_tool_btn.is_visible():
            add_tool_btn.click()
            auth_page.wait_for_timeout(500)
            ap.close_modal_if_open()

    def test_agent_set_instructions(self, auth_page, base_url):
        ap = AppsPage(auth_page, base_url)
        ap.goto()
        ap.open_app(AGENT_NAME)
        instruction_area = auth_page.locator(
            "textarea[placeholder*='instruction' i], textarea[placeholder*='prompt' i]"
        ).first
        if instruction_area.is_visible():
            instruction_area.fill("You are a helpful test agent.")


class TestWorkflowCreation:
    def test_create_workflow(self, auth_page, base_url):
        ap = AppsPage(auth_page, base_url)
        ap.goto()
        ap.click_create_app()
        ap.select_app_type("Workflow")
        ap.fill_app_name(WORKFLOW_NAME)
        ap.fill_app_description("Automated test workflow")
        ap.confirm_create()
        expect(auth_page).not_to_have_url(f"{base_url}/apps", timeout=10_000)

    def test_workflow_canvas_visible(self, auth_page, base_url):
        ap = AppsPage(auth_page, base_url)
        ap.goto()
        ap.open_app(WORKFLOW_NAME)
        canvas = auth_page.locator(
            "[class*='react-flow'], [class*='workflow-canvas'], [class*='canvas']"
        ).first
        expect(canvas).to_be_visible(timeout=10_000)

    def test_workflow_has_start_node(self, auth_page, base_url):
        ap = AppsPage(auth_page, base_url)
        ap.goto()
        ap.open_app(WORKFLOW_NAME)
        start_node = auth_page.locator(
            "[class*='start-node'], [data-type='start'], [class*='node']:has-text('Start')"
        ).first
        expect(start_node).to_be_visible(timeout=10_000)

    def test_workflow_add_llm_node(self, auth_page, base_url):
        ap = AppsPage(auth_page, base_url)
        ap.goto()
        ap.open_app(WORKFLOW_NAME)
        add_node_btn = auth_page.get_by_role("button", name="Add node").or_(
            auth_page.locator("[class*='add-node'], [title*='add' i]")
        ).first
        if add_node_btn.is_visible():
            add_node_btn.click()
            auth_page.wait_for_timeout(500)
            llm_option = auth_page.get_by_text("LLM").first
            if llm_option.is_visible():
                llm_option.click()
            ap.close_modal_if_open()


class TestChatFlowCreation:
    def test_create_chatflow(self, auth_page, base_url):
        ap = AppsPage(auth_page, base_url)
        ap.goto()
        ap.click_create_app()
        ap.select_app_type("Chat Flow")
        ap.fill_app_name(CHATFLOW_NAME)
        ap.confirm_create()
        expect(auth_page).not_to_have_url(f"{base_url}/apps", timeout=10_000)

    def test_chatflow_canvas_visible(self, auth_page, base_url):
        ap = AppsPage(auth_page, base_url)
        ap.goto()
        ap.open_app(CHATFLOW_NAME)
        canvas = auth_page.locator(
            "[class*='react-flow'], [class*='workflow-canvas']"
        ).first
        expect(canvas).to_be_visible(timeout=10_000)


class TestAppManagement:
    def test_duplicate_app(self, auth_page, base_url):
        ap = AppsPage(auth_page, base_url)
        ap.goto()
        ap.duplicate_app(CHATBOT_NAME)
        ap.goto()
        # A copy should now appear
        copies = auth_page.locator(f"[class*='app-card']:has-text('{CHATBOT_NAME}')")
        assert copies.count() >= 2, "Expected at least 2 copies after duplicate"

    def test_delete_app(self, auth_page, base_url):
        ap = AppsPage(auth_page, base_url)
        ap.goto()
        # Delete the duplicate created above
        copy_card = auth_page.locator(
            f"[class*='app-card']:has-text('Copy of {CHATBOT_NAME}')"
        ).or_(
            auth_page.locator(f"[class*='app-card']:has-text('{CHATBOT_NAME}')")
        ).last
        name_text = copy_card.locator("[class*='app-name'], h3, h4").first.inner_text()
        ap.delete_app(name_text)
        expect(auth_page.get_by_text(name_text)).not_to_be_visible(timeout=8_000)
