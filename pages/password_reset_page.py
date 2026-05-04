from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

class PasswordResetPage(BasePage):
    # Locators
    NEW_PASSWORD = (By.ID, "password-new")
    CONFIRM_PASSWORD = (By.ID, "password-confirm")
    SUBMIT_BTN = (By.XPATH, "//button[@type='submit' or contains(normalize-space(), 'Submit') or contains(normalize-space(), 'Update')]")
    ALT_SUBMIT_BTN = (By.XPATH, "//input[@type='submit' or contains(@value, 'Submit') or contains(@value, 'Update')]")
    PASSWORD_ERROR = (By.XPATH, "//*[contains(@class, 'error') or contains(@class, 'alert') or @id='input-error-password']")

    def reset_password(self, new_password):
        """Sets a new password on the 'Update Password' screen with explicit waits."""
        # Wait for the fields to be present
        self.wait_for_element(self.NEW_PASSWORD)
        
        self.send_keys(self.NEW_PASSWORD, new_password)
        self.send_keys(self.CONFIRM_PASSWORD, new_password)
        
        # Ensure submit control is in view and click. Keycloak themes can render
        # this as either a button or an input.
        submit_btn = self._first_clickable([self.SUBMIT_BTN, self.ALT_SUBMIT_BTN])
        self.driver.execute_script("arguments[0].scrollIntoView(true);", submit_btn)
        
        try:
            submit_btn.click()
        except:
            # Fallback to JavaScript click if standard click fails
            self.driver.execute_script("arguments[0].click();", submit_btn)

    def _first_clickable(self, locators, timeout=15):
        last_error = None
        for locator in locators:
            try:
                return WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(locator))
            except Exception as error:
                last_error = error
        raise last_error
