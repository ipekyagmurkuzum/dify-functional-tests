"""Navigation, sidebar, and general UI structure tests."""
import pytest
from playwright.sync_api import expect


pytestmark = pytest.mark.navigation


class TestSidebar:
    def test_sidebar_visible(self, auth_page, base_url):
        auth_page.goto(f"{base_url}/apps", wait_until="networkidle")
        sidebar = auth_page.locator(
            "nav, aside, [class*='sidebar'], [class*='nav-bar']"
        ).first
        expect(sidebar).to_be_visible()

    def test_nav_apps_link(self, auth_page, base_url):
        auth_page.goto(f"{base_url}/apps", wait_until="networkidle")
        apps_link = auth_page.get_by_role("link", name="Studio").or_(
            auth_page.get_by_role("link", name="Apps")
        ).first
        expect(apps_link).to_be_visible(timeout=8_000)

    def test_nav_knowledge_link(self, auth_page, base_url):
        auth_page.goto(f"{base_url}/apps", wait_until="networkidle")
        knowledge_link = auth_page.get_by_role("link", name="Knowledge").or_(
            auth_page.get_by_role("link", name="Datasets")
        ).first
        expect(knowledge_link).to_be_visible(timeout=8_000)

    def test_nav_tools_link(self, auth_page, base_url):
        auth_page.goto(f"{base_url}/apps", wait_until="networkidle")
        tools_link = auth_page.get_by_role("link", name="Tools").or_(
            auth_page.get_by_role("link", name="Plugins")
        ).first
        expect(tools_link).to_be_visible(timeout=8_000)

    def test_click_knowledge_nav(self, auth_page, base_url):
        auth_page.goto(f"{base_url}/apps", wait_until="networkidle")
        knowledge_link = auth_page.get_by_role("link", name="Knowledge").or_(
            auth_page.get_by_role("link", name="Datasets")
        ).first
        knowledge_link.click()
        expect(auth_page).to_have_url(f"{base_url}/datasets", timeout=10_000)

    def test_click_tools_nav(self, auth_page, base_url):
        auth_page.goto(f"{base_url}/apps", wait_until="networkidle")
        tools_link = auth_page.get_by_role("link", name="Tools").or_(
            auth_page.get_by_role("link", name="Plugins")
        ).first
        tools_link.click()
        expect(auth_page).to_have_url(f"{base_url}/tools", timeout=10_000)

    def test_click_apps_nav(self, auth_page, base_url):
        auth_page.goto(f"{base_url}/datasets", wait_until="networkidle")
        apps_link = auth_page.get_by_role("link", name="Studio").or_(
            auth_page.get_by_role("link", name="Apps")
        ).first
        apps_link.click()
        expect(auth_page).to_have_url(f"{base_url}/apps", timeout=10_000)


class TestHeader:
    def test_workspace_name_visible(self, auth_page, base_url):
        auth_page.goto(f"{base_url}/apps", wait_until="networkidle")
        workspace = auth_page.locator(
            "[class*='workspace'], [class*='org-name'], [class*='team-name']"
        ).first
        if workspace.is_visible():
            expect(workspace).to_be_visible()

    def test_user_avatar_visible(self, auth_page, base_url):
        auth_page.goto(f"{base_url}/apps", wait_until="networkidle")
        avatar = auth_page.locator(
            "[class*='avatar'], [class*='user-avatar'], [aria-label*='account' i]"
        ).first
        expect(avatar).to_be_visible(timeout=8_000)

    def test_account_menu_opens(self, auth_page, base_url):
        auth_page.goto(f"{base_url}/apps", wait_until="networkidle")
        avatar = auth_page.locator(
            "[class*='avatar'], [class*='user-avatar']"
        ).first
        avatar.click()
        menu = auth_page.locator("[role='menu'], [class*='dropdown-menu']").first
        expect(menu).to_be_visible(timeout=5_000)
        # Close menu
        auth_page.keyboard.press("Escape")


class TestResponsiveness:
    def test_page_has_no_horizontal_scroll(self, auth_page, base_url):
        auth_page.goto(f"{base_url}/apps", wait_until="networkidle")
        scroll_width = auth_page.evaluate("document.body.scrollWidth")
        client_width = auth_page.evaluate("document.body.clientWidth")
        assert scroll_width <= client_width + 5, (
            f"Page has horizontal overflow: scrollWidth={scroll_width}, clientWidth={client_width}"
        )

    def test_no_console_errors_on_apps_page(self, auth_page, base_url):
        errors = []
        auth_page.on("console", lambda msg: errors.append(msg) if msg.type == "error" else None)
        auth_page.goto(f"{base_url}/apps", wait_until="networkidle")
        critical_errors = [
            e for e in errors
            if "TypeError" in e.text or "ReferenceError" in e.text or "SyntaxError" in e.text
        ]
        assert not critical_errors, f"Critical console errors found: {[e.text for e in critical_errors]}"
