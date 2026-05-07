from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoAlertPresentException
import time

def test_logout(driver, base_url):
    # Navigate to Home
    driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
    time.sleep(3)
    
    driver.click_profile_circle()
    
    # Click Logout button
    logout_btn_xpath = "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div/div/div[4]/div/div[2]/div/button/div/div"
    driver.find_element(By.XPATH, logout_btn_xpath).click()
    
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
