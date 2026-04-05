from playwright.sync_api import Page, expect
from enums.timeout_enum import Timeout
from utils.allure_helper import attach_screenshot
import os
from datetime import datetime

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def navigate(self, url: str):
        self.page.goto(url)
        self.page.wait_for_load_state("networkidle", timeout=Timeout.NETWORK_IDLE.value)

    def click_element(self, locator: str):
        self.page.wait_for_selector(locator, state="visible", timeout=Timeout.DEFAULT.value)
        self.page.wait_for_selector(locator, state="visible")
        self.page.click(locator)

    def fill_text(self, locator: str, text: str):
        self.page.wait_for_selector(locator, state="visible", timeout=Timeout.DEFAULT.value)
        self.page.fill(locator, "")
        self.page.fill(locator, text)
        expect(self.page.locator(locator)).to_have_value(text)

    def get_text(self, locator: str) -> str:
        self.page.wait_for_selector(locator, state="visible", timeout=Timeout.DEFAULT.value)
        return self.page.text_content(locator)

    def is_visible(self, locator: str) -> bool:
        try:
            expect(self.page.locator(locator)).to_be_visible(timeout=Timeout.DEFAULT.value)
            return True
        except:
            return False

    def take_screenshot(self, name: str):
        os.makedirs("screenshots", exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        screenshot_path = f"screenshots/{name}_{timestamp}.png"
        self.page.screenshot(path=screenshot_path)
        attach_screenshot(self.page, name)

    def wait_for_url(self, url_pattern: str):
        self.page.wait_for_url(url_pattern)