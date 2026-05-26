from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class HeaderPage(BasePage):
    THEME_TOGGLE_BTN = (By.ID, "theme-toggle-switch")

    def toggle_theme(self):
        try:
            self.click(self.THEME_TOGGLE_BTN)
        except Exception:
            self.js_click(self.wait_for_element(self.THEME_TOGGLE_BTN))
