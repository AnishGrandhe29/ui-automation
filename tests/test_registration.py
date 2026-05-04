import pytest
import uuid
import re
import random
from pages.registration_page import RegistrationPage
from pages.mailinator_page import MailinatorPage
from pages.login_page import LoginPage
from pages.password_reset_page import PasswordResetPage
from utils.excel_utils import ExcelUtils

@pytest.mark.usefixtures("driver_setup")
class TestRegistration:

    def test_register_and_login_via_mailinator(self, base_url):
        # 1. Setup Data
        unique_id = str(uuid.uuid4())[:8]
        inbox_name = f"testuser_{unique_id}"
        email = f"{inbox_name}@mailinator.com"
        first_name = "Auto"
        last_name = "Test"
        mobile = str(random.randint(6995000001, 6999999999))
        final_password = "Test@123"

        reg_page = RegistrationPage(self.driver)
        mail_page = MailinatorPage(self.driver)
        login_page = LoginPage(self.driver)
        reset_page = PasswordResetPage(self.driver)

        # 2. Register
        self.driver.get(base_url)
        reg_page.register_user(first_name, last_name, email, mobile)
        reg_page.wait_for_success_screen()
        
        # 3. Get Credentials from Mailinator
        mail_page.open_inbox(inbox_name)
        assert mail_page.open_latest_email(), "Email did not arrive in time"
        
        creds = mail_page.get_credentials()
        temp_id = creds['id']
        temp_pass = creds['password']
        
        assert temp_id and temp_pass, f"Failed to extract credentials from email: {creds}"
        print(f"Extracted Credentials - ID: {temp_id}, Pass: {temp_pass}")

        # 4. First Login with temporary credentials
        self.driver.get(base_url)
        login_page.login(temp_id, temp_pass)

        # 5. Handle Password Reset
        reset_page.reset_password(final_password)

        # 6. Verify Final Login/Dashboard
        assert "callmeooo/4healths" in self.driver.current_url

        # 7. Log to Excel
        user_info = {
            "First_Name": first_name,
            "Last_Name": last_name,
            "Email": email,
            "Username_ID": temp_id,
            "Password": final_password,
            "Mobile": mobile
        }
        ExcelUtils.append_user_to_excel("data/registered_users.xlsx", user_info)
