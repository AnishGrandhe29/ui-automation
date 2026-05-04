from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

class LoginPage(BasePage):
    # Locators
    LOGIN_BUTTON = (By.ID, "lp-login-button")
    USERNAME_FIELD = (By.ID, "username")
    PASSWORD_FIELD = (By.ID, "password")
    SUBMIT_BUTTON = (By.XPATH, "//*[@type='submit' or self::button[contains(normalize-space(), 'Login') or contains(normalize-space(), 'Sign In')] or self::input[contains(@value, 'Login') or contains(@value, 'Sign In')]]")

    def login(self, username, password):
        self.click(self.LOGIN_BUTTON)
        self.wait_for_element(self.USERNAME_FIELD, timeout=20)
        self._set_input_value(self.USERNAME_FIELD, username)
        self._set_input_value(self.PASSWORD_FIELD, password)
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.SUBMIT_BUTTON)).click()

    def _set_input_value(self, locator, value):
        element = self.wait_for_element(locator, timeout=10)
        self.driver.execute_script(
            """
            const element = arguments[0];
            const value = arguments[1];
            element.focus();
            element.value = value;
            element.dispatchEvent(new Event('input', { bubbles: true }));
            element.dispatchEvent(new Event('change', { bubbles: true }));
            """,
            element,
            value
        )
