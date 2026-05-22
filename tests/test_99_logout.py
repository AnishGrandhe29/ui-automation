from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoAlertPresentException
import time

def test_logout(driver, base_url):
    # Navigate to Home
    driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
    time.sleep(3)
    
    driver.click_profile_circle()
    
    # Click Logout button (id: signout-button)
    logout_btn = driver.find_element(By.ID, "signout-button")
    driver.execute_script("arguments[0].click();", logout_btn)
    
    # Handle the alert
    time.sleep(2)
    try:
        alert = driver.switch_to.alert
        print(f"Alert text: {alert.text}")
        alert.accept()
    except NoAlertPresentException:
        print("No alert appeared during logout")
    
    # Verify logout (e.g. redirected to login page)
    time.sleep(3)
    assert "login" in driver.current_url.lower() or "4healths" in driver.current_url.lower()


# with ids
"""
- Click on sign out (id: signout-button)
- Accept browser alert
"""