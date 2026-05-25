from selenium.webdriver.common.by import By
import time
from utils.config import Config

def test_login(driver, base_url):
    print(f"Logging in with standard credentials from .env: {Config.TEST_USER}")
    
    # Navigate back to 4healths to perform login
    driver.get(base_url)
    time.sleep(1.5)
    
    # Click Login Button
    driver.find_element(By.ID, "lp-login-button").click()
    time.sleep(0.5)
    
    # Login with the credentials from config
    driver.find_element(By.ID, "username").clear()
    driver.find_element(By.ID, "username").send_keys(Config.TEST_USER)
    
    driver.find_element(By.ID, "password").clear()
    driver.find_element(By.ID, "password").send_keys(Config.TEST_PASSWORD)
    
    driver.find_element(By.ID, "kc-login").click()
    
    # Dynamic wait for redirect to home page
    for _ in range(20):
        if "home" in driver.current_url.lower():
            break
        time.sleep(0.5)
    
    # Redirected to home
    assert "home" in driver.current_url.lower()

