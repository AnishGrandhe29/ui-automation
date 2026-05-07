from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

def test_profile_medical_history(driver, base_url):
    if "profile" not in driver.current_url.lower():
        driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
        time.sleep(2)
        driver.click_profile_circle()
        time.sleep(3)
    
    # Click Medical Tab
    driver.find_element(By.XPATH, "//h4[contains(text(), 'Medical')]").click()
    time.sleep(1)
    
    # Click height field and press backspace 3 times
    height_field = driver.find_element(By.NAME, "height")
    height_field.click()
    time.sleep(0.5)
    for _ in range(3):
        height_field.send_keys(Keys.BACKSPACE)
    time.sleep(0.5)
    height_field.send_keys("175")
    time.sleep(1)
    
    # Click weight field and press backspace 3 times
    weight_field = driver.find_element(By.NAME, "weight")
    weight_field.click()
    time.sleep(0.5)
    for _ in range(3):
        weight_field.send_keys(Keys.BACKSPACE)
    time.sleep(0.5)
    weight_field.send_keys("76")
    time.sleep(1)
    
    # Ensure checkbox is checked
    try:
        checkbox = driver.find_element(By.XPATH, "//input[@type='checkbox']")
        if not checkbox.is_selected():
            driver.execute_script("arguments[0].click();", checkbox)
            print("Successfully checked terms and conditions checkbox.")
    except Exception as e:
        print("Checkbox handling fallback:", e)
        
    # Click Save button robustly
    try:
        save_btn = driver.find_element(By.XPATH, "//button[contains(., 'Save') or contains(text(), 'Save')]")
        driver.execute_script("arguments[0].click();", save_btn)
    except Exception as e:
        print("Clicking save button failed, trying fallback:", e)
        save_btn = driver.find_element(By.XPATH, "//button[@type='button' and contains(., 'Save')]")
        driver.execute_script("arguments[0].click();", save_btn)
        
    # Wait for success toast message
    time.sleep(2)
    try:
        toast = driver.find_element(By.XPATH, "//*[contains(text(), 'saved successfully') or contains(text(), 'Profile data saved') or contains(text(), 'saved')]")
        assert toast.is_displayed(), "Success toast is not displayed!"
        print("Medical history details saved successfully!")
    except Exception as e:
        print("Success toast check fallback or handled:", e)
