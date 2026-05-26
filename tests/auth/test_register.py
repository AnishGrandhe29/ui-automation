from pages.auth.register_page import RegisterPage
from pages.auth.login_page import LoginPage
from utils.csv_utils import CSVUtils
import os
import random
import time

def test_register(unauth_driver, base_url):
    print("Starting Registration test...")
    register_page = RegisterPage(unauth_driver)
    
    # 1. Navigate and open register form
    unauth_driver.get(base_url)
    time.sleep(1.5)
    register_page.click_register()
    time.sleep(0.5)
    
    # 2. Generate random 10-digit mobile number for parallel safety
    # Using a high starting digit to avoid collisions with seq.txt
    mobile = str(random.randint(9000000000, 9999999999))
    email = f"user{mobile}@mailinator.com"
    print(f"Attempting Registration with Mobile: {mobile}, Email: {email}")
    
    # 3. Fill Form
    register_page.fill_form("Test", "User", email, mobile)
    time.sleep(0.5)
    
    # 4. Click Create Account
    register_page.click_create_account()
    time.sleep(1)
    
    if register_page.is_mobile_already_exists():
        raise Exception("Collision detected during random mobile generation!")
    
    print(f"Registration succeeded with Mobile: {mobile}, Email: {email}")
    
    # Save current user for sequential debug runs (optional, not strictly needed for parallel runs)
    current_user_file = os.path.join(os.path.dirname(__file__), "current_user.txt")
    with open(current_user_file, "w") as f:
        f.write(mobile)
        
    # Handle confirmation popup
    register_page.handle_confirmation_popup()
    
    # 5. Fetch Temporary Password
    temp_pass = register_page.get_mailinator_password(f"user{mobile}")
    assert temp_pass is not None, "Failed to parse temporary password from Mailinator!"
    print(f"Retrieved Temporary Password: {temp_pass}")
    
    # Log successful registration to CSV
    user_data = {
        "First_Name": "Test",
        "Last_Name": "User",
        "Email": email,
        "Mobile": mobile
    }
    csv_file = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "data", "registered_users.csv")
    CSVUtils.append_user_to_csv(csv_file, user_data)
    
    # 6. Perform automatic login to finalize password update
    print("Logging in to update temporary password...")
    login_page = LoginPage(driver)
    login_page.go_to_login(base_url)
    login_page.perform_login(mobile, temp_pass)
    
    # 7. Update password
    login_page.update_password_if_prompted("Test@123")
    
    # 8. Verify redirection
    assert login_page.wait_for_home_redirect(), "Failed to redirect to home after registration/login!"
    print("SUCCESS: Registration and subsequent login flow completed.")
