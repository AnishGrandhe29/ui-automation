from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
import time

class LoginPage(BasePage):
    LOGIN_BTN = (By.ID, "lp-login-button")
    ALT_LOGIN_BTN = (By.XPATH, "//button[contains(text(), 'Login')]")
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    KC_LOGIN_BTN = (By.ID, "kc-login")
    
    NEW_PASS_INPUT = (By.ID, "password-new")
    CONFIRM_PASS_INPUT = (By.ID, "password-confirm")
    SUBMIT_NEW_PASS_BTN = (By.ID, "kc-submit")
    ALT_SUBMIT_NEW_PASS_BTN = (By.XPATH, "//input[@type='submit' or @value='Submit']")

    def go_to_login(self, base_url):
        self.driver.get(base_url)
        time.sleep(1)
        try:
            btn = self.wait_for_element(self.LOGIN_BTN, timeout=5)
            self.js_click(btn)
        except Exception:
            try:
                btn = self.wait_for_element(self.ALT_LOGIN_BTN, timeout=5)
                self.js_click(btn)
            except Exception:
                pass

    def perform_login(self, username, password):
        un = self.wait_for_element(self.USERNAME_INPUT)
        un.clear()
        un.send_keys(username)
        
        pw = self.wait_for_element(self.PASSWORD_INPUT)
        pw.clear()
        pw.send_keys(password)
        
        login = self.wait_for_element(self.KC_LOGIN_BTN)
        self.js_click(login)

    def update_password_if_prompted(self, new_password):
        try:
            np = self.wait_for_element(self.NEW_PASS_INPUT, timeout=4)
            cp = self.wait_for_element(self.CONFIRM_PASS_INPUT, timeout=2)
            np.send_keys(new_password)
            cp.send_keys(new_password)
            
            try:
                submit = self.wait_for_element(self.ALT_SUBMIT_NEW_PASS_BTN)
                ActionChains(self.driver).move_to_element(submit).click().perform()
            except Exception:
                submit = self.wait_for_element(self.SUBMIT_NEW_PASS_BTN)
                self.js_click(submit)
                
            time.sleep(2)
        except Exception:
            pass

    def wait_for_home_redirect(self):
        WebDriverWait(self.driver, 15).until(lambda d: "home" in d.current_url.lower())
        return "home" in self.driver.current_url.lower()
