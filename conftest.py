import os
from dotenv import load_dotenv

load_dotenv()

import pytest
from playwright.sync_api import Browser, BrowserContext, Page, Playwright

from enums.url_enum import AppURL
from utils.allure_helper import attach_screenshot

@pytest.fixture(scope="session")
def browser_type():
    browser_name = os.getenv("BROWSER", "chromium")
    return browser_name

@pytest.fixture(scope="session")
def browser(playwright: Playwright, browser_type):
    if browser_type == "chromium":
        browser = playwright.chromium.launch(headless=os.getenv("HEADLESS", "true").lower() == "true")
    elif browser_type == "firefox":
        browser = playwright.firefox.launch(headless=os.getenv("HEADLESS", "true").lower() == "true")
    elif browser_type == "webkit":
        browser = playwright.webkit.launch(headless=os.getenv("HEADLESS", "true").lower() == "true")
    else:
        raise ValueError(f"Unsupported browser: {browser_type}")
    yield browser
    browser.close()

@pytest.fixture(scope="function")
def context(browser: Browser):
    context = browser.new_context()
    yield context
    context.close()

@pytest.fixture(scope="function")
def page(context: BrowserContext):
    page = context.new_page()
    yield page
    page.close()

@pytest.fixture(scope="session")
def base_url():
    return AppURL.BASE.value

@pytest.fixture(autouse=True)
def capture_screenshot_on_failure(request, page: Page):
    yield
    if request.node.rep_call.failed:
        attach_screenshot(page, f"failure_{request.node.name}")
        # Also save to screenshots/
        import os
        from datetime import datetime
        os.makedirs("screenshots", exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        screenshot_path = f"screenshots/{request.node.name}_{timestamp}.png"
        page.screenshot(path=screenshot_path)

def pytest_configure(config):
    from enums.marker_enum import Marker
    for marker in Marker:
        config.addinivalue_line("markers", f"{marker.value}: {marker.name.lower()} test suite")