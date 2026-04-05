import allure
from playwright.sync_api import Page

def attach_screenshot(page: Page, name: str):
    screenshot = page.screenshot()
    allure.attach(screenshot, name=name, attachment_type=allure.attachment_type.PNG)