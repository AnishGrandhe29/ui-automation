from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class PasswordResetPage(BasePage):
    # Locators
    NEW_PASSWORD = (By.ID, "password-new")
    CONFIRM_PASSWORD = (By.ID, "password-confirm")
    SUBMIT_BTN = (By.XPATH, "//button[contains(text(), 'Submit')]")
    ALT_SUBMIT_BTN = (By.XPATH, "//input[@type='submit' or @value='Submit']")

    def reset_password(self, new_password):
        """Sets a new password on the 'Update Password' screen with explicit waits."""
        # Wait for the fields to be present
        self.wait_for_element(self.NEW_PASSWORD)
        
        self.send_keys(self.NEW_PASSWORD, new_password)
        self.send_keys(self.CONFIRM_PASSWORD, new_password)
        
        # Ensure button is in view and click
        submit_btn = self.wait_for_element(self.SUBMIT_BTN)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", submit_btn)
        
        try:
            self.click(self.SUBMIT_BTN)
        except:
            # Fallback to JavaScript click if standard click fails
            self.driver.execute_script("arguments[0].click();", submit_btn)
