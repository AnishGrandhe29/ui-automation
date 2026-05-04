import pytest
import time
import os
from pages.registration_page import RegistrationPage
from pages.mailinator_page import MailinatorPage
from pages.login_page import LoginPage
from pages.password_reset_page import PasswordResetPage
from utils.excel_utils import ExcelUtils
from utils.config import Config
from utils.data_generator import get_next_test_data

@pytest.mark.usefixtures("driver_setup")
class TestRegistration:
    """
    E2E Registration Suite
    - Uses source-code backed locators for stability.
    - Implements sequential mobile/email tracking.
    - Handles existing user conflicts with automatic retries.
    - Logs results to a persistent Excel database.
    """

    def test_end_to_end_registration_flow(self, base_url):
        # 1. Initialize Pages
        reg_page = RegistrationPage(self.driver)
        mail_page = MailinatorPage(self.driver)
        login_page = LoginPage(self.driver)
        reset_page = PasswordResetPage(self.driver)

        # 2. Sequential Registration with Conflict Handling
        max_retries = 10 # Increased retries for robustness
        registered = False
        mobile, email, inbox_name = None, None, None
        
        for attempt in range(max_retries):
            mobile, email, inbox_name = get_next_test_data()
            print(f"\n--- Registration Attempt {attempt + 1} ---")
            print(f"Target Mobile: {mobile} | Target Email: {email}")
            
            self.driver.get(base_url)
            reg_page.open_registration_modal()
            reg_page.register_user(Config.REG_FIRST_NAME, Config.REG_LAST_NAME, email, mobile)
            
            # Wait for success OR detect error fast
            success = reg_page.wait_for_success_screen(timeout=45)
            
            if not success:
                error_text = reg_page.get_any_error_text()
                if error_text and ("exists" in error_text.lower() or "already" in error_text.lower()):
                    print(f"Result: Conflict detected ({error_text}). Incrementing...")
                    continue
                else:
                    print(f"Result: UNEXPECTED ERROR ({error_text}). Retrying with next ID...")
                    continue
            
            registered = True
            print(f"Result: SUCCESS - Registration confirmed for {mobile}")
            time.sleep(3) # Stabilize before Mailinator check
            break

        assert registered, "Could not complete registration after multiple sequential attempts."
        
        # 3. Verification via Mailinator
        print(f"Action: Checking Mailinator inbox '{inbox_name}'...")
        mail_page.open_inbox(inbox_name)
        assert mail_page.open_latest_email(), f"Verification email did not arrive for {inbox_name}"
        
        creds = mail_page.get_credentials()
        temp_id, temp_pass = creds['id'], creds['password']
        assert temp_id and temp_pass, "Credentials extraction failed."
        print(f"Action: Extracted Temp Credentials -> ID: {temp_id}")

        # 4. Mandatory First-Time Password Reset
        self.driver.get(base_url)
        login_page.login(temp_id, temp_pass)
        print("Action: Performing mandatory password reset...")
        reset_page.reset_password(Config.REG_FINAL_PASSWORD)

        # 5. Final Verification
        time.sleep(2)
        final_url = self.driver.current_url.lower()
        assert (
            "callmeooo/4healths" in final_url
            or "callmeooo/home" in final_url
            or "dashboard" in final_url
        ), f"Failed to reach dashboard/home. Current URL: {self.driver.current_url}"
        print("Final Status: Registration and Login Complete!")

        # 6. Persistent Data Logging
        data_dir = os.path.abspath("data")
        excel_path = os.path.join(data_dir, "registered_users.xlsx")
        
        user_info = {
            "First_Name": Config.REG_FIRST_NAME,
            "Last_Name": Config.REG_LAST_NAME,
            "Email": email,
            "Username_ID": temp_id,
            "Password": Config.REG_FINAL_PASSWORD,
            "Mobile": mobile
        }
        ExcelUtils.append_user_to_excel(excel_path, user_info)
