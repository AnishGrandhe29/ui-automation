from selenium.webdriver.common.by import By
import time

def test_login(driver, base_url):
    print("Logging in with standard credentials: 919573464433")
    
    # Navigate back to 4healths to perform login
    driver.get(base_url)
    time.sleep(2)
    
    # Click Login Button
    driver.find_element(By.ID, "lp-login-button").click()
    time.sleep(3)
    
    # Login with the standard credentials
    driver.find_element(By.ID, "username").clear()
    driver.find_element(By.ID, "username").send_keys("919573464433")
    
    driver.find_element(By.ID, "password").clear()
    driver.find_element(By.ID, "password").send_keys("Anuj@123")
    
    driver.find_element(By.ID, "kc-login").click()
    time.sleep(5)
    
    # Redirected to home
    assert "home" in driver.current_url.lower()
