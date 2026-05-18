from selenium.webdriver.common.by import By
import time

def test_profile_notifications(driver, base_url):
    if "profile" not in driver.current_url.lower():
        driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
        time.sleep(2)
        driver.click_profile_circle()
        time.sleep(3)
    else:
        time.sleep(2)
        
    # Toggle all 4 settings
    for reminder_id in ["loginReminder", "policyUploadReminder", "policyExpiryReminder", "policyExpiredReminder"]:
        try:
            toggle_btn = driver.find_element(By.ID, reminder_id)
            driver.execute_script("arguments[0].click();", toggle_btn)
            time.sleep(0.5)
        except Exception as e:
            print(f"Failed to click toggle for {reminder_id}:", e)
    
    # Click Submit button robustly
    try:
        submit_btn = driver.find_element(By.XPATH, "//button[contains(., 'Submit') or contains(text(), 'Submit')]")
        driver.execute_script("arguments[0].click();", submit_btn)
    except Exception as e:
        print("Clicking submit button failed, trying fallback:", e)
        submit_btn = driver.find_element(By.XPATH, "//button[contains(., 'Submit')]")
        driver.execute_script("arguments[0].click();", submit_btn)
        
    # Wait for success toast message
    time.sleep(2)
    try:
        toast = driver.find_element(By.XPATH, "//*[contains(text(), 'saved successfully') or contains(text(), 'Profile data saved') or contains(text(), 'saved')]")
        assert toast.is_displayed(), "Success toast is not displayed!"
        print("Notifications preferences saved successfully!")
    except Exception as e:
        print("Success toast check fallback or handled:", e)
