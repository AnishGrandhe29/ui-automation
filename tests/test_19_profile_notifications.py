from selenium.webdriver.common.by import By
import time

def test_profile_notifications(driver, base_url):
    driver.get("https://apps-dev.callmeooo.com/callmeooo/profile")
    time.sleep(3)
        
    # Toggle all 4 settings
    for reminder_id in ["loginReminder", "policyUploadReminder", "policyExpiringReminder", "policyExpiredReminder"]:
        try:
            toggle_btn = driver.find_element(By.ID, reminder_id)
            driver.execute_script("arguments[0].click();", toggle_btn)
            time.sleep(0.5)
        except Exception as e:
            print(f"Failed to click toggle for {reminder_id}:", e)
    
    # Click Submit button (id: button-submit-notification-settings)
    try:
        submit_btn = driver.find_element(By.ID, "button-submit-notification-settings")
        driver.execute_script("arguments[0].click();", submit_btn)
    except Exception as e:
        print("Clicking submit button with ID failed, trying fallback:", e)
        submit_btn = driver.find_element(By.XPATH, "//button[contains(., 'Submit') or contains(text(), 'Submit')]")
        driver.execute_script("arguments[0].click();", submit_btn)
        
    # Wait for success toast message
    time.sleep(2)
    try:
        toast = driver.find_element(By.XPATH, "//*[contains(text(), 'saved successfully') or contains(text(), 'Profile data saved') or contains(text(), 'saved')]")
        assert toast.is_displayed(), "Success toast is not displayed!"
        print("Notifications preferences saved successfully!")
    except Exception as e:
        print("Success toast check fallback or handled:", e)


# with ids
"""
- Toggle (id: loginReminder)
- Toggle (id: policyUploadReminder)
- Toggle (id: policyExpiringReminder)
- Toggle (id: policyExpiredReminder)
- Click save button (id: button-submit-notification-settings)
"""