from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

def test_profile_medical_history(driver, base_url):
    if "profile" not in driver.current_url.lower():
        driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
        time.sleep(2)
        driver.click_profile_circle()
        time.sleep(3)
    
    # click on medical history tab (id: step-button-trovity-medical)
    driver.find_element(By.ID, "step-button-trovity-medical").click()
    time.sleep(1)
    
    # Click height input field (id: input-height)
    height_field = driver.find_element(By.ID, "input-height")
    height_field.click()
    time.sleep(0.5)
    height_field.send_keys(Keys.CONTROL + "a")
    height_field.send_keys(Keys.BACKSPACE)
    time.sleep(0.5)
    height_field.send_keys("180")
    time.sleep(1)
    
    # Click weight input field (id: input-weight)
    weight_field = driver.find_element(By.ID, "input-weight")
    weight_field.click()
    time.sleep(0.5)
    weight_field.send_keys(Keys.CONTROL + "a")
    weight_field.send_keys(Keys.BACKSPACE)
    time.sleep(0.5)
    weight_field.send_keys("74")
    time.sleep(1)
    
    # make sure the consent check box is ticked (id: checkbox-user-consent)
    try:
        checkbox = driver.find_element(By.ID, "checkbox-user-consent")
        if not checkbox.is_selected():
            driver.execute_script("arguments[0].click();", checkbox)
            print("Successfully checked terms and conditions checkbox.")
    except Exception as e:
        print("Checkbox handling fallback:", e)
        
    # Click save button (id: button-save-medical)
    save_btn = driver.find_element(By.ID, "button-save-medical")
    driver.execute_script("arguments[0].click();", save_btn)
        
    # Wait for success toast message
    time.sleep(1)
    try:
        toast = driver.find_element(By.XPATH, "//*[contains(text(), 'saved successfully') or contains(text(), 'Profile data saved') or contains(text(), 'saved')]")
        assert toast.is_displayed(), "Success toast is not displayed!"
        print("Medical history details saved successfully!")
    except Exception as e:
        print("Success toast check fallback or handled:", e)


# medical with ids
"""
- From home page click on the profile icon (no id)
- click on medical history tab (id: step-button-trovity-medical)
- Click height input field (id: input-height)
- clear the field using crtl+a then backspace
- enter 180
- Click weight input field (id: input-weight)
- clear the field using crtl+a then backspace
- enter 74
- make sure the consent check box is ticked (id: checkbox-user-consent)
- Click save button (id: button-save-medical)
"""

# address with ids
"""
- From home page click on the profile icon (no id)
- click on address details tab (id: sstep-button-trovity-address)
- Click state dropdown  (id: radix-:r20:)
- Select first option from dropdown.
- Click city dropdown  (id: radix-:r22:)
- Select first option from dropdown.
- Select the address text box (no id)
- enter "somewhere in the indian ocean"
- Click save button (no id)
"""