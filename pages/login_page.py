from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    # Locators
    LOGIN_BUTTON = (By.ID, "lp-login-button")
    USERNAME_FIELD = (By.ID, "username")
    PASSWORD_FIELD = (By.ID, "password")

    def login(self, username, password):
        self.click(self.LOGIN_BUTTON)
        self.send_keys(self.USERNAME_FIELD, username)
        self.send_keys(self.PASSWORD_FIELD, password)
        # We can also add a submit click or press Enter
        self.driver.find_element(*self.PASSWORD_FIELD).send_keys("\ue007") # Enter key
