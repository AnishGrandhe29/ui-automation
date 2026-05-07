from selenium.webdriver.common.by import By
import time

def test_CH_pwned_password(driver, base_url):
    driver.get("https://apps-dev.callmeooo.com/callmeooo/profile")
    time.sleep(2)
    driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
    time.sleep(1)
    
    # Click Cyber Health card
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div/div/div/div[4]/div[4]/div/div[2]/div[2]/p").click()
    time.sleep(1)
    
    # Use robust selectors for password check
    password_input = driver.find_element(By.XPATH, "//input[@placeholder='Enter password to check security...']")
    password_input.clear()
    password_input.send_keys("Anuj@123")
    
    # Click Check Now
    driver.find_element(By.XPATH, "//button[.//span[text()='Check Now']]").click()
    
    # Wait for result and check another password button
    time.sleep(2)
    check_another_btn = driver.find_element(By.XPATH, "//*[contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'check another password')]")
    assert check_another_btn.is_displayed()

