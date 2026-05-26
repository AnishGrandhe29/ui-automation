from selenium.webdriver.common.by import By
from pages.financial_health.fh_dashboard_page import FHDashboardPage

class FHFreeConsultationPage(FHDashboardPage):
    CALLBACK_BTN = (By.XPATH, "//*[contains(text(), 'Health Insurance')]/ancestor::div[contains(@class, 'relative') or contains(@class, 'border') or contains(@class, 'rounded') or contains(@class, 'flex') or contains(@class, 'p-')]//button[contains(., 'GET A CALLBACK') or contains(text(), 'GET A CALLBACK') or contains(., 'CALLBACK') or contains(., 'Callback')] | .relative:nth-child(3) .whitespace-nowrap")
    OKAY_BTN = (By.XPATH, "//div[contains(@class, 'fixed') or @role='dialog']//button[contains(translate(text(), 'OKAY', 'okay'), 'okay')] | //button[contains(translate(text(), 'OKAY', 'okay'), 'okay')] | //button[contains(text(), 'Okay') or contains(text(), 'OKAY') or contains(text(), 'okay')] | //div[@role='dialog']//button")

    def click_get_callback(self):
        try:
            btn = self.wait_for_element(self.CALLBACK_BTN)
            self.js_click(btn)
        except Exception:
            btn = self.wait_for_element((By.CSS_SELECTOR, ".relative:nth-child(3) .whitespace-nowrap"))
            self.js_click(btn)

    def click_okay_on_success_dialog(self):
        try:
            from selenium.webdriver.support.ui import WebDriverWait
            WebDriverWait(self.driver, 10).until(
                lambda d: len([elem for elem in d.find_elements(*self.OKAY_BTN) if elem.is_displayed()]) > 0
            )
            elements = self.driver.find_elements(*self.OKAY_BTN)
            for elem in elements:
                if elem.is_displayed():
                    self.js_click(elem)
                    return
        except Exception:
            try:
                fallback = self.wait_for_element((By.XPATH, "//div[@role='dialog']//button | //div[contains(@class, 'fixed')]//button"))
                self.js_click(fallback)
            except Exception:
                pass
