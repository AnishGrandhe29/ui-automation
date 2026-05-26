from pages.auth.login_page import LoginPage
from utils.config import Config

def test_login(unauth_driver, base_url):
    print(f"Logging in with standard credentials from .env: {Config.TEST_USER}")
    
    login_page = LoginPage(unauth_driver)
    login_page.go_to_login(base_url)
    
    login_page.perform_login(Config.TEST_USER, Config.TEST_PASSWORD)
    
    assert login_page.wait_for_home_redirect(), f"Failed to redirect to home. Current URL: {unauth_driver.current_url}"
    print("SUCCESS: Explicit standalone login test passed.")

