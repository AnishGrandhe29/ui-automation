from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ProfileNotificationsPage(BasePage):
    SUBMIT_BTN = (By.XPATH, "//*[@id='button-submit-notification-settings'] | //button[contains(., 'Submit') or contains(text(), 'Submit')]")
    TOAST = (By.XPATH, "//*[contains(text(), 'saved successfully') or contains(text(), 'Profile data saved') or contains(text(), 'saved')]")

    def toggle_reminder(self, reminder_id: str):
        try:
            btn = self.wait_for_element((By.ID, reminder_id))
            self.js_click(btn)
        except Exception:
            pass

    def toggle_all_reminders(self):
        reminders = ["loginReminder", "policyUploadReminder", "policyExpiringReminder", "policyExpiredReminder"]
        for r_id in reminders:
            self.toggle_reminder(r_id)

    def save(self):
        self.js_click(self.wait_for_element(self.SUBMIT_BTN))

    def verify_success_toast(self):
        toast = self.wait_for_element(self.TOAST)
        return toast.is_displayed()
