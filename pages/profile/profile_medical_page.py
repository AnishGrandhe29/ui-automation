from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage

class ProfileMedicalPage(BasePage):
    TAB = (By.ID, "step-button-trovity-medical")
    HEIGHT_FIELD = (By.ID, "input-height")
    WEIGHT_FIELD = (By.ID, "input-weight")
    CONSENT_CHECKBOX = (By.ID, "checkbox-user-consent")
    SAVE_BTN = (By.ID, "button-save-medical")
    TOAST = (By.XPATH, "//*[contains(text(), 'saved successfully') or contains(text(), 'Profile data saved') or contains(text(), 'saved')]")

    def go_to_medical_tab(self):
        self.click(self.TAB)

    def set_height(self, height: str):
        el = self.wait_for_element(self.HEIGHT_FIELD)
        el.click()
        el.send_keys(Keys.CONTROL + "a")
        el.send_keys(Keys.BACKSPACE)
        el.send_keys(height)

    def set_weight(self, weight: str):
        el = self.wait_for_element(self.WEIGHT_FIELD)
        el.click()
        el.send_keys(Keys.CONTROL + "a")
        el.send_keys(Keys.BACKSPACE)
        el.send_keys(weight)

    def agree_to_consent(self):
        try:
            checkbox = self.wait_for_element(self.CONSENT_CHECKBOX)
            if not checkbox.is_selected():
                self.js_click(checkbox)
        except Exception:
            pass

    def save(self):
        self.js_click(self.wait_for_element(self.SAVE_BTN))

    def verify_success_toast(self):
        toast = self.wait_for_element(self.TOAST)
        return toast.is_displayed()
