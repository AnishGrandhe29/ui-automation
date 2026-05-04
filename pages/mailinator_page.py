from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time

class MailinatorPage(BasePage):
    # Locators
    FIRST_EMAIL = (By.XPATH, "//table[contains(@class, 'table-striped')]/tbody/tr[1]")
    EMAIL_BODY_IFRAME = (By.ID, "html_msg_body")
    EMAIL_CONTENT = (By.TAG_NAME, "body")

    def open_inbox(self, inbox_name):
        url = f"https://www.mailinator.com/v4/public/inboxes.jsp?to={inbox_name}"
        self.driver.get(url)

    def open_latest_email(self):
        # Wait a bit for email to arrive
        max_retries = 10
        for i in range(max_retries):
            try:
                self.click(self.FIRST_EMAIL)
                return True
            except:
                time.sleep(5)
                self.driver.refresh()
        return False

    def get_credentials(self):
        """Extracts ID and Password from the email body with robust waits."""
        # Wait for iframe to be available and switch
        time.sleep(2) # Brief pause for rendering
        self.driver.switch_to.frame(self.driver.find_element(*self.EMAIL_BODY_IFRAME))
        
        # Wait for the specific text to appear
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        WebDriverWait(self.driver, 15).until(
            EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Your login credentials')]"))
        )
        
        text = self.driver.find_element(*self.EMAIL_CONTENT).text
        print(f"DEBUG: Raw Email Text Found:\n{text}") # To see exactly what is failing
        self.driver.switch_to.default_content()
        
        # Robust regex: Handle potential spaces, tabs, and special characters
        import re
        id_match = re.search(r"ID:\s*(\w+)", text)
        # Password might contain symbols, so we use \S+ but handle the label carefully
        pass_match = re.search(r"Password:\s*(\S+)", text) or re.search(r"Password:(\S+)", text)
        
        creds = {
            "id": id_match.group(1) if id_match else None,
            "password": pass_match.group(1) if pass_match else None
        }
        return creds
