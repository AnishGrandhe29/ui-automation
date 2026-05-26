from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CyberHealthPage(BasePage):
    # Locators
    # We use a robust fallback xpath for the cyber health card or the text
    CYBER_HEALTH_CARD = (By.XPATH, "//*[contains(text(), 'Cyber Health')] | //div[@id='root']/div/div/div/main/section/div/div/div/div/div/div[4]/div[4]/div/div[2]/div[2]/p")
    PASSWORD_INPUT = (By.ID, "pwned-password-input")
    CHECK_NOW_BTN = (By.ID, "pwned-password-check-btn")
    CHECK_ANOTHER_BTN = (By.ID, "pwned-check-another-btn")

    def navigate_to_cyber_health(self):
        # Assumes already on home page
        self.click(self.CYBER_HEALTH_CARD)

    def check_password_pwned(self, password: str):
        self.send_keys(self.PASSWORD_INPUT, password)
        self.click(self.CHECK_NOW_BTN)

    def is_check_another_button_visible(self) -> bool:
        return self.is_visible(self.CHECK_ANOTHER_BTN)
