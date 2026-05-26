from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.auth.login_page import LoginPage
from utils.config import Config

def test_logout(unauth_driver, base_url):
    wait = WebDriverWait(unauth_driver, 10)
    
    # 1. Login explicitly to isolate this test from worker sessions
    print("Isolating logout test: logging in explicitly...")
    login_page = LoginPage(unauth_driver)
    login_page.go_to_login(base_url)
    login_page.perform_login(Config.TEST_USER, Config.TEST_PASSWORD)
    login_page.wait_for_home_redirect()
    
    # 2. Click profile circle
    print("Opening profile dropdown...")
    unauth_driver.click_profile_circle()
    
    # 3. Click Logout button (id: signout-button)
    print("Clicking signout...")
    logout_btn = wait.until(EC.element_to_be_clickable((By.ID, "signout-button")))
    unauth_driver.execute_script("arguments[0].click();", logout_btn)
    
    # 4. Handle the alert
    try:
        wait.until(EC.alert_is_present())
        alert = unauth_driver.switch_to.alert
        print(f"Alert text: {alert.text}")
        alert.accept()
    except Exception:
        print("No alert appeared during logout or timeout")
    
    # 5. Verify logout
    wait.until(lambda d: "login" in d.current_url.lower() or "4healths" in d.current_url.lower())
    assert "login" in unauth_driver.current_url.lower() or "4healths" in unauth_driver.current_url.lower()
    print("SUCCESS: Logout verified and isolated.")