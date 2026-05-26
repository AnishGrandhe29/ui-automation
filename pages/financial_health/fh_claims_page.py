from selenium.webdriver.common.by import By
from pages.financial_health.fh_dashboard_page import FHDashboardPage

class FHClaimsPage(FHDashboardPage):
    RAISE_CLAIM_BTN = (By.XPATH, "//button[contains(., 'Raise a Claim') or contains(., 'RAISE A CLAIM')] | //*[contains(@class, 'bg-yellow-600') or contains(@class, 'primary-gradient')]")
    SUBMIT_BTN = (By.XPATH, "//button[contains(., 'Submit') or contains(., 'Claim') or contains(., 'Raise')] | //*[contains(@class, 'primary-gradient')]")
    
    def click_raise_claim(self):
        try:
            btn = self.wait_for_element(self.RAISE_CLAIM_BTN)
            self.js_click(btn)
            from selenium.webdriver.support.ui import WebDriverWait
            from selenium.webdriver.support import expected_conditions as EC
            WebDriverWait(self.driver, 10).until(EC.presence_of_element_located((By.XPATH, "//input[@type='file']")))
        except Exception:
            pass

    def upload_file(self, input_id: str, label: str, file_path: str):
        locator = (By.XPATH, f"//*[@id='{input_id}'] | //label[contains(., '{label}')]/following::input[@type='file'][1] | //input[@type='file' and contains(@id, '{input_id.split('-')[-1]}')]")
        try:
            el = self.wait_for_element(locator)
            el.send_keys(file_path)
        except Exception:
            pass
            
    def submit_claim(self):
        el = self.wait_for_element(self.SUBMIT_BTN)
        self.js_click(el)
