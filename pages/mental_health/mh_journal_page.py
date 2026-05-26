from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class MHJournalPage(BasePage):
    JOURNAL_CARD_BTN = (By.XPATH, "//h4[contains(text(), 'Journal Writing')]/parent::div/following-sibling::button | //div[@id='root']/div/div/div/main/section/div/div/div[2]/div[3]/div[2]/div[2]/div/button | //button[contains(., 'Start') and ancestor::div[contains(., 'Journal')]]")
    MODE_BTN = (By.ID, "gratitude-journal-take-my-time-btn")
    TEXTAREA = (By.ID, "gratitude-journal-entry-input")
    SUBMIT_BTN = (By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div/div[2]/div[3]/div[2]/button/span | //button[contains(., 'Submit') or contains(., 'Save')] | //*[contains(text(), 'Submit') or contains(text(), 'Save')]/parent::button")
    CONTINUE_BTN = (By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div/div[4]/button | //*[normalize-space(text())='CONTINUE' or normalize-space(text())='Continue']")

    def start_journal_writing(self):
        try:
            self.click(self.JOURNAL_CARD_BTN)
        except Exception:
            self.js_click(self.wait_for_element(self.JOURNAL_CARD_BTN))
        self.js_click(self.wait_for_element(self.MODE_BTN))

    def write_entry(self, text: str):
        el = self.wait_for_element(self.TEXTAREA)
        el.click()
        self.driver.execute_script("""
            var element = arguments[0];
            var val = arguments[1];
            var setter = Object.getOwnPropertyDescriptor(window.HTMLTextAreaElement.prototype, 'value').set;
            setter.call(element, val);
            element.dispatchEvent(new Event('input', { bubbles: true }));
            element.dispatchEvent(new Event('change', { bubbles: true }));
        """, el, text)
        
        # Dispatch space to trigger react events
        try:
            from selenium.webdriver.common.action_chains import ActionChains
            actions = ActionChains(self.driver)
            actions.move_to_element(el).click().send_keys(" ").perform()
        except Exception:
            pass

    def save_entry(self):
        try:
            self.click(self.SUBMIT_BTN)
        except Exception:
            self.js_click(self.wait_for_element(self.SUBMIT_BTN))

    def handle_streak_popup_or_verify_toast(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        try:
            WebDriverWait(self.driver, 5).until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'day streak') or contains(text(), 'saved successfully') or contains(text(), 'Journal entry')]")))
        except Exception:
            pass
            
        day_streak_elements = self.driver.find_elements(By.XPATH, "//*[contains(text(), 'day streak')]")
        if any(el.is_displayed() for el in day_streak_elements):
            try:
                self.click(self.CONTINUE_BTN)
            except Exception:
                self.js_click(self.wait_for_element(self.CONTINUE_BTN))
            return True
            
        # Verify toast
        toast = self.wait_for_element((By.XPATH, "//*[contains(text(), 'saved successfully') or contains(text(), 'Journal entry')]"))
        assert toast.is_displayed(), "Success toast is not displayed!"
        return True
