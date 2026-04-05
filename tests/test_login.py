import allure
import pytest
from pages.login_page import LoginPage
from pages.home_page import HomePage
from enums.user_enum import UserType, UserPassword
from enums.url_enum import AppURL
from enums.marker_enum import Marker

@allure.feature("Login")
class TestLogin:

    @pytest.mark.smoke
    @allure.story("Valid Login")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_valid_login(self, page, base_url):
        with allure.step("Navigate to login page"):
            login_page = LoginPage(page)
            login_page.navigate(base_url + AppURL.LOGIN.value)

        with allure.step("Login with standard user"):
            home_page = HomePage(page)
            login_page.login(UserType.STANDARD_USER.value, UserPassword.PASSWORD.value)

        with allure.step("Verify login success"):
            assert home_page.is_logged_in()

    @pytest.mark.regression
    @allure.story("Invalid Login")
    @allure.severity(allure.severity_level.NORMAL)
    def test_invalid_login(self, page, base_url):
        with allure.step("Navigate to login page"):
            login_page = LoginPage(page)
            login_page.navigate(base_url + AppURL.LOGIN.value)

        with allure.step("Login with wrong credentials"):
            login_page.fill_text(LoginPage.USERNAME_INPUT, "wrong_user")
            login_page.fill_text(LoginPage.PASSWORD_INPUT, "wrong_pass")
            login_page.click_element(LoginPage.LOGIN_BUTTON)

        with allure.step("Verify error message"):
            assert login_page.is_error_visible()

    @pytest.mark.regression
    @allure.story("Locked User Login")
    @allure.severity(allure.severity_level.NORMAL)
    def test_locked_user_login(self, page, base_url):
        with allure.step("Navigate to login page"):
            login_page = LoginPage(page)
            login_page.navigate(base_url + AppURL.LOGIN.value)

        with allure.step("Login with locked user"):
            login_page.login(UserType.LOCKED_USER.value, UserPassword.PASSWORD.value)

        with allure.step("Verify locked error"):
            assert "locked" in login_page.get_error_message().lower()

    @pytest.mark.smoke
    @allure.story("Page Title After Login")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_page_title_after_login(self, page, base_url):
        with allure.step("Navigate to login page"):
            login_page = LoginPage(page)
            login_page.navigate(base_url + AppURL.LOGIN.value)

        with allure.step("Login with standard user"):
            home_page = HomePage(page)
            login_page.login(UserType.STANDARD_USER.value, UserPassword.PASSWORD.value)

        with allure.step("Verify page title"):
            assert home_page.get_page_title() == "Products"

    @pytest.mark.regression
    @allure.story("Product Count After Login")
    @allure.severity(allure.severity_level.MINOR)
    def test_product_count_after_login(self, page, base_url):
        with allure.step("Navigate to login page"):
            login_page = LoginPage(page)
            login_page.navigate(base_url + AppURL.LOGIN.value)

        with allure.step("Login with standard user"):
            home_page = HomePage(page)
            login_page.login(UserType.STANDARD_USER.value, UserPassword.PASSWORD.value)

        with allure.step("Verify product count"):
            assert home_page.get_product_count() == 6