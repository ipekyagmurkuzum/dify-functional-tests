"""Smoke tests — fast checks that the site is up and core pages load."""
import pytest
from playwright.sync_api import expect


pytestmark = pytest.mark.smoke


class TestSmoke:
    def test_site_is_reachable(self, page, base_url):
        response = page.goto(base_url, wait_until="domcontentloaded")
        assert response is not None and response.ok or page.url.startswith(base_url)

    def test_login_page_reachable(self, page, base_url):
        page.goto(f"{base_url}/signin", wait_until="domcontentloaded")
        expect(page.locator("input[type='password']").first).to_be_visible(timeout=10_000)

    def test_apps_page_after_login(self, auth_page, base_url):
        auth_page.goto(f"{base_url}/apps", wait_until="networkidle")
        expect(auth_page).to_have_url(f"{base_url}/apps")

    def test_knowledge_page_after_login(self, auth_page, base_url):
        auth_page.goto(f"{base_url}/datasets", wait_until="networkidle")
        expect(auth_page).to_have_url(f"{base_url}/datasets")

    def test_tools_page_after_login(self, auth_page, base_url):
        auth_page.goto(f"{base_url}/tools", wait_until="networkidle")
        expect(auth_page).to_have_url(f"{base_url}/tools")
