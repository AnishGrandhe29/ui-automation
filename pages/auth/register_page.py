from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
import time
import re

class RegisterPage(BasePage):
    REGISTER_BTN = (By.XPATH, "//button[@id='lp-register-button'] | //button[contains(text(), 'Register')] | //div[contains(@class, 'flex')]//button[2]")
    FIRST_NAME_INPUT = (By.NAME, "firstName")
    LAST_NAME_INPUT = (By.NAME, "lastName")
    EMAIL_INPUT = (By.NAME, "email")
    MOBILE_INPUT = (By.NAME, "mobile")
    CREATE_ACCOUNT_BTN = (By.XPATH, "//button[contains(text(), 'Create Account')] | //div[@id='lp-root']/div[2]/div/div/div[2]/div[3]/button")
    ALREADY_EXISTS_ERROR = (By.XPATH, "//*[contains(text(), 'already exists') or contains(text(), 'mobileNumber')]")
    CONFIRMATION_POPUP_BTN = (By.XPATH, "//div[@id='lp-root']/div[2]/div/div/div/div/div/button")

    def click_register(self):
        try:
            btn = self.wait_for_element(self.REGISTER_BTN, timeout=5)
            self.js_click(btn)
        except Exception:
            pass

    def fill_form(self, first_name, last_name, email, mobile):
        fn = self.wait_for_element(self.FIRST_NAME_INPUT)
        fn.click()
        fn.send_keys(Keys.CONTROL + "a")
        fn.send_keys(Keys.BACKSPACE)
        fn.send_keys(first_name)
        
        ln = self.wait_for_element(self.LAST_NAME_INPUT)
        ln.click()
        ln.send_keys(Keys.CONTROL + "a")
        ln.send_keys(Keys.BACKSPACE)
        ln.send_keys(last_name)
        
        em = self.wait_for_element(self.EMAIL_INPUT)
        em.click()
        em.send_keys(Keys.CONTROL + "a")
        em.send_keys(Keys.BACKSPACE)
        em.send_keys(email)
        
        mb = self.wait_for_element(self.MOBILE_INPUT)
        mb.click()
        mb.send_keys(Keys.CONTROL + "a")
        mb.send_keys(Keys.BACKSPACE)
        mb.send_keys(mobile)

    def click_create_account(self):
        try:
            btn = self.wait_for_element(self.CREATE_ACCOUNT_BTN)
            ActionChains(self.driver).move_to_element(btn).click().perform()
        except Exception:
            self.js_click(btn)

    def is_mobile_already_exists(self):
        try:
            error_elem = self.wait_for_element(self.ALREADY_EXISTS_ERROR, timeout=2)
            return error_elem.is_displayed()
        except Exception:
            return False

    def handle_confirmation_popup(self):
        try:
            btn = self.wait_for_element(self.CONFIRMATION_POPUP_BTN, timeout=3)
            self.js_click(btn)
        except Exception:
            pass

    def get_mailinator_password(self, inbox_name):
        self.driver.execute_script("window.open('');")
        self.driver.switch_to.window(self.driver.window_handles[-1])
        
        self.driver.get("https://www.mailinator.com/")
        
        search_input = self.wait_for_element((By.ID, "search"))
        search_input.clear()
        search_input.send_keys(inbox_name)
        
        self.driver.find_element(By.XPATH, "//button[@value='Search for public inbox for free']").click()
        
        temp_pass = None
        for attempt in range(6):
            try:
                email_td = self.wait_for_element((By.XPATH, "//td[contains(text(), 'ooO welcomes you') or contains(text(), 'welcomes you') or contains(text(), 'Welcome') or contains(text(), 'ooO')]"), timeout=5)
                email_td.click()
                time.sleep(1)
                break
            except Exception:
                time.sleep(5)
                try:
                    inbox_input = self.driver.find_element(By.ID, "inbox_field")
                    inbox_input.clear()
                    inbox_input.send_keys(inbox_name)
                    self.driver.find_element(By.XPATH, "//button[@onclick=\"subInbox($('#inbox_field').val());\"]").click()
                except Exception:
                    self.driver.refresh()
        
        try:
            self.driver.switch_to.frame("html_msg_body")
            try:
                pass_element = self.driver.find_element(By.XPATH, "//*[normalize-space(text())='Password:']/following::td[1]")
                temp_pass = pass_element.text.strip()
            except Exception:
                body_text = self.driver.find_element(By.TAG_NAME, "body").text
                match = re.search(r'password\s*(?:is)?\s*[:\-]?\s*([A-Za-z0-9@#\$\%]+)', body_text, re.IGNORECASE)
                if match:
                    temp_pass = match.group(1).strip()
                else:
                    words = re.findall(r'\b[A-Za-z0-9@#\$\%]{8,20}\b', body_text)
                    temp_pass = words[0] if words else None
            self.driver.switch_to.default_content()
        except Exception:
            self.driver.switch_to.default_content()
            
        self.driver.close()
        self.driver.switch_to.window(self.driver.window_handles[0])
        return temp_pass
