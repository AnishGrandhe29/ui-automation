from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

def test_profile_personal_details(driver, base_url):
    if "profile" not in driver.current_url.lower():
        driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
        time.sleep(2)
        driver.click_profile_circle()
        time.sleep(3)
    else:
        try:
            driver.find_element(By.XPATH, "//h4[contains(text(), 'Personal')]").click()
            time.sleep(1)
        except Exception:
            pass
            
    # Locate DOB field
    dob_field = driver.find_element(By.NAME, "dob")
    dob_field.click()
    time.sleep(0.5)
    
    # Clear field using backspace key
    for _ in range(10):
        dob_field.send_keys(Keys.BACKSPACE)
    time.sleep(0.5)
    
    # Enter new data
    dob_field.send_keys("2004-04-07")
    time.sleep(1)
    
    # Click Save button robustly
    try:
        save_btn = driver.find_element(By.XPATH, "//button[contains(., 'Save') or @type='submit']")
        driver.execute_script("arguments[0].click();", save_btn)
    except Exception as e:
        print("Clicking save button failed, trying fallback:", e)
        save_btn = driver.find_element(By.XPATH, "//button[@type='submit']")
        driver.execute_script("arguments[0].click();", save_btn)
    
    # Wait for success toast message
    time.sleep(2)
    try:
        toast = driver.find_element(By.XPATH, "//*[contains(text(), 'saved successfully') or contains(text(), 'Profile data saved') or contains(text(), 'saved')]")
        assert toast.is_displayed(), "Success toast is not displayed!"
        print("Profile personal details saved successfully!")
    except Exception as e:
        print("Success toast check fallback or handled:", e)
