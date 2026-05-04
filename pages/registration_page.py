from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class RegistrationPage(BasePage):
    # Locators
    REGISTER_LINK = (By.ID, "lp-register-button")
    FIRST_NAME = (By.CSS_SELECTOR, "input[placeholder='Enter your first name']")
    LAST_NAME = (By.CSS_SELECTOR, "input[placeholder='Enter your last name']")
    EMAIL = (By.CSS_SELECTOR, "input[placeholder='Enter your email address']")
    MOBILE = (By.CSS_SELECTOR, "input[placeholder='Enter your mobile number']")
    CREATE_ACCOUNT_BTN = (By.XPATH, "//button[contains(text(), 'Create Account')]")
    SUCCESS_MSG = (By.XPATH, "//*[contains(text(), 'Your account has been created successfully')]")

    def register_user(self, first_name, last_name, email, mobile):
        self.click(self.REGISTER_LINK)
        self.send_keys(self.FIRST_NAME, first_name)
        self.send_keys(self.LAST_NAME, last_name)
        self.send_keys(self.EMAIL, email)
        self.send_keys(self.MOBILE, mobile)
        self.click(self.CREATE_ACCOUNT_BTN)

    def wait_for_success_screen(self):
        """Waits for the 'Welcome to ooO!' success modal to appear."""
        return self.wait_for_element(self.SUCCESS_MSG)
