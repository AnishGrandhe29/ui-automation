from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage

class ProfileFinancePage(BasePage):
    TAB = (By.ID, "step-button-trovity-finance")
    EMP_DROPDOWN = (By.ID, "radix-:r1l:")
    EMP_OPTION = (By.XPATH, "//div[@role='option' or contains(@class, 'option')]")
    INCOME_FIELD = (By.ID, "input-annual-income")
    LOANS_DROPDOWN = (By.ID, "radix-:r1n:")
    LOANS_OPTION = (By.XPATH, "//div[@role='option' or contains(@class, 'option')]")
    SAVE_BTN = (By.ID, "button-save-finance")
    TOAST = (By.XPATH, "//*[contains(text(), 'saved successfully') or contains(text(), 'Profile data saved') or contains(text(), 'saved')]")

    def go_to_finance_tab(self):
        self.js_click(self.wait_for_element(self.TAB))

    def select_employment_type(self):
        self.js_click(self.wait_for_element(self.EMP_DROPDOWN))
        self.js_click(self.wait_for_element(self.EMP_OPTION))

    def set_annual_income(self, amount: str):
        el = self.wait_for_element(self.INCOME_FIELD)
        el.click()
        el.send_keys(Keys.CONTROL + "a")
        el.send_keys(Keys.BACKSPACE)
        el.send_keys(amount)

    def select_loans(self):
        self.js_click(self.wait_for_element(self.LOANS_DROPDOWN))
        self.js_click(self.wait_for_element(self.LOANS_OPTION))

    def save(self):
        self.js_click(self.wait_for_element(self.SAVE_BTN))

    def verify_success_toast(self):
        toast = self.wait_for_element(self.TOAST)
        return toast.is_displayed()
