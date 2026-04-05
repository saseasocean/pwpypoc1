from pages.base_page import BasePage
from config.secrets import decrypt_text

class LoginPage(BasePage):
    USERNAME_INPUT = "[data-test='username']"
    PASSWORD_INPUT = "[data-test='password']"
    LOGIN_BUTTON = "[data-test='login-button']"
    ERROR_MESSAGE = "[data-test='error']"

    def login(self, username: str, password: str):
        decrypted_username = decrypt_text(username)
        decrypted_password = decrypt_text(password)
        self.fill_text(self.USERNAME_INPUT, decrypted_username)
        self.fill_text(self.PASSWORD_INPUT, decrypted_password)
        self.click_element(self.LOGIN_BUTTON)

    def get_error_message(self) -> str:
        return self.get_text(self.ERROR_MESSAGE)

    def is_error_visible(self) -> bool:
        return self.is_visible(self.ERROR_MESSAGE)