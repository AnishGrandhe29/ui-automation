from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import allure

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def wait_for_element(self, locator, timeout=None):
        wait = WebDriverWait(self.driver, timeout) if timeout else self.wait
        try:
            return wait.until(EC.visibility_of_element_located(locator))
        except TimeoutException:
            allure.attach(self.driver.get_screenshot_as_png(), name="Timeout_Failure", attachment_type=allure.attachment_type.PNG)
            raise

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def send_keys(self, locator, text):
        element = self.wait_for_element(locator)
        element.clear()
        element.send_keys(text)

    def is_visible(self, locator):
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def scroll_to_element(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", element)

    def js_click(self, element):
        self.driver.execute_script("arguments[0].click();", element)

    def _select_dropdown(self, trigger_locator, option_text: str):
        """
        Robust helper for custom React Dropdowns (Radix UI).
        1. Clicks the trigger.
        2. Waits for the portal content to appear.
        3. Clicks the option matching the text.
        """
        # 1. Click the trigger
        trigger = self.wait.until(EC.element_to_be_clickable(trigger_locator))
        self.js_click(trigger)

        # 2. Find the option in the portal (often appended to body)
        # Radix items usually have role='menuitem' or role='option'
        option_xpath = (By.XPATH, f"//div[@role='menuitem' or @role='option' or contains(@class, 'MenuItem')][normalize-space()='{option_text}']")
        
        try:
            option_el = self.wait.until(EC.element_to_be_clickable(option_xpath))
            self.js_click(option_el)
        except TimeoutException:
            # Fallback: try finding by text anywhere in a visible popover/portal
            fallback_xpath = (By.XPATH, f"//*[contains(@data-radix-portal, '')]//*[normalize-space()='{option_text}']")
            option_el = self.wait.until(EC.element_to_be_clickable(fallback_xpath))
            self.js_click(option_el)
