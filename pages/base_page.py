from playwright.sync_api import Page, expect


class BasePage:
    def __init__(self, page: Page, base_url: str):
        self.page = page
        self.base_url = base_url

    def navigate(self, path: str = ""):
        self.page.goto(f"{self.base_url}{path}", wait_until="networkidle")

    def wait_for_toast(self, text: str = None, timeout: int = 8_000):
        toast = self.page.locator(
            "[class*='toast'], [class*='notification'], [role='alert'], [class*='message']"
        ).first
        toast.wait_for(state="visible", timeout=timeout)
        if text:
            expect(toast).to_contain_text(text, timeout=timeout)
        return toast

    def wait_for_loading_to_finish(self, timeout: int = 15_000):
        self.page.wait_for_load_state("networkidle", timeout=timeout)
        spinner = self.page.locator("[class*='loading'], [class*='spinner']")
        if spinner.count() > 0:
            spinner.first.wait_for(state="hidden", timeout=timeout)

    def close_modal_if_open(self):
        close_btn = self.page.locator(
            "button[aria-label='Close'], button[class*='close'], .modal button[class*='cancel']"
        )
        if close_btn.count() > 0:
            close_btn.first.click()
            self.page.wait_for_timeout(300)
