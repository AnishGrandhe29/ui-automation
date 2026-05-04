from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException
from pages.base_page import BasePage
import time

class RegistrationPage(BasePage):
    # Trigger
    REGISTER_TRIGGER = (By.ID, "lp-register-button")
    MODAL = (By.XPATH, "//h3[normalize-space()='Create Your Account']/ancestor::div[contains(@class, 'relative')][1]")
    
    # Precise Locators from ooo-ui source code (RegistrationModal.tsx)
    FIRST_NAME = (By.NAME, "firstName")
    LAST_NAME = (By.NAME, "lastName")
    EMAIL = (By.NAME, "email")
    MOBILE = (By.NAME, "mobile")
    
    # Buttons - Targeted Specifically to button tag to avoid matching the Modal Title (h3)
    # Using normalize-space to handle potential leading/trailing spaces in React rendering
    CREATE_ACCOUNT_BTN = (By.XPATH, "//button[contains(normalize-space(), 'Create Account')]")
    LOGIN_AFTER_SUCCESS_BTN = (By.XPATH, "//button[contains(normalize-space(), 'Log in to Your Account')]")
    
    # Success Messages
    SUCCESS_MSG = (By.XPATH, "//*[contains(text(), 'Your account has been created successfully')]")
    
    # Error Messages
    SUBMISSION_ERROR = (By.XPATH, "//*[contains(@class, 'text-sm') and (contains(@class, 'color-error') or contains(@class, 'danger') or contains(@class, 'red-'))]")
    FIELD_ERRORS = (By.XPATH, "//p[contains(@class, 'text-sm') and (contains(@class, 'danger') or contains(@class, 'red-'))]")
    MOBILE_EXISTS_ERROR = (By.XPATH, "//*[self::p or self::div][contains(@class, 'text-sm') and contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'mobile') and (contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'exists') or contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'already'))]")
    EMAIL_EXISTS_ERROR = (By.XPATH, "//*[self::p or self::div][contains(@class, 'text-sm') and contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'email') and (contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'exists') or contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'already'))]")

    def _visible_elements(self, locator, timeout=1):
        wait = WebDriverWait(
            self.driver,
            timeout,
            poll_frequency=0.2,
            ignored_exceptions=(StaleElementReferenceException,)
        )
        try:
            return wait.until(EC.visibility_of_all_elements_located(locator))
        except TimeoutException:
            return []

    def _is_visible_fast(self, locator, timeout=1):
        return bool(self._visible_elements(locator, timeout=timeout))

    def open_registration_modal(self):
        """Clicks the Register button on the landing page."""
        print("Action: Opening Registration Modal...")
        self.click(self.REGISTER_TRIGGER)
        self.wait_for_element(self.FIRST_NAME, timeout=10)

    def register_user(self, first_name, last_name, email, mobile):
        """Fills the registration form and clicks submit."""
        print(f"Action: Filling registration data for {mobile}...")
        self.send_keys(self.FIRST_NAME, first_name)
        self.send_keys(self.LAST_NAME, last_name)
        self.send_keys(self.EMAIL, email)
        self.send_keys(self.MOBILE, mobile)
        
        # Let React apply the last controlled-input update and clear transient
        # per-character mobile validation messages.
        time.sleep(0.3)
        
        print("Action: Locating Create Account button...")
        # Scroll to the bottom of the modal if needed
        try:
            btn = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.CREATE_ACCOUNT_BTN))
            self.scroll_to_element(btn)
            time.sleep(0.2)
            
            print("Action: Hitting Create Account button...")
            try:
                # Try regular click first
                btn.click()
            except Exception as e:
                print(f"Debug: Regular click failed ({str(e)[:50]}), using JS click...")
                self.js_click(btn)
        except Exception as e:
            print(f"CRITICAL: Could not find Create Account button! Error: {e}")
            # Fallback: Try to find any button with 'Create' in it that isn't the title
            fallback_btn = self.driver.find_element(By.XPATH, "//button[contains(.,'Create')]")
            self.js_click(fallback_btn)

    def get_any_error_text(self):
        """Checks for any error message visible in the modal."""
        for locator in (self.MOBILE_EXISTS_ERROR, self.EMAIL_EXISTS_ERROR, self.SUBMISSION_ERROR, self.FIELD_ERRORS):
            for element in self._visible_elements(locator, timeout=1):
                text = element.text.strip()
                if text:
                    return text
        
        return None

    def wait_for_success_screen(self, timeout=20):
        """Waits for the success modal while checking for errors to fail fast."""
        print(f"Action: Waiting up to {timeout}s for success screen...")
        end_time = time.time() + timeout
        last_error = None
        while time.time() < end_time:
            if self._is_visible_fast(self.SUCCESS_MSG, timeout=1):
                print("Result: Success message detected!")
                return True
            
            error = self.get_any_error_text()
            if error:
                last_error = error
                lower_error = error.lower()
                if "creating account" not in lower_error:
                    print(f"Result: Error detected -> {error}")
                    return False
            
            time.sleep(0.5)
        
        if last_error:
            print(f"Result: Timed out waiting for success. Last visible error -> {last_error}")
        return False
