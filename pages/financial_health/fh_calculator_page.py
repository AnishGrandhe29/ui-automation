from selenium.webdriver.common.by import By
from pages.financial_health.fh_dashboard_page import FHDashboardPage

class FHCalculatorPage(FHDashboardPage):
    CALCULATE_BTN = (By.XPATH, "//button[contains(., 'Calculate') or contains(., 'Coverage')] | //span[contains(text(), 'Calculate')] | //button[@type='submit']")
    
    def fill_input(self, field_id: str, label_text: str, value: str):
        locator = (By.XPATH, f"//*[@id='{field_id}'] | //input[@name='{label_text.lower()}'] | //label[contains(translate(., 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), '{label_text.lower()}')]/following::input[1] | //input[contains(translate(@placeholder, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), '{label_text.lower()}')]")
        el = self.wait_for_element(locator)
        el.clear()
        el.send_keys(value)

    def set_age(self, age: str):
        self.fill_input("input-age", "Age", age)

    def set_height(self, height: str):
        self.fill_input("input-height", "Height", height)
        
    def set_weight(self, weight: str):
        self.fill_input("input-weight", "Weight", weight)

    def select_male_gender(self):
        locator = (By.XPATH, "//*[contains(text(), 'Male')] | (//button[contains(@class, 'cursor-pointer') or contains(@class, 'p-3')])[1] | (//div[contains(@class, 'cursor-pointer') or contains(@class, 'p-3')])[1]")
        el = self.wait_for_element(locator)
        self.js_click(el)

    def select_health_conditions(self):
        try:
            el = self.driver.find_element(By.NAME, "conditions")
            self.js_click(el)
        except Exception:
            options = self.driver.find_elements(By.XPATH, "//*[contains(@class, 'ml-2') or contains(@class, 'flex')]/input[@type='checkbox']")
            clicked = 0
            for opt in options:
                if opt.is_displayed() and not opt.is_selected():
                    self.js_click(opt)
                    clicked += 1
                    if clicked >= 3:
                        break

    def calculate(self):
        el = self.wait_for_element(self.CALCULATE_BTN)
        self.js_click(el)
