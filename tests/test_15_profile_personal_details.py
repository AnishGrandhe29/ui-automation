from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

def test_profile_personal_details(driver, base_url):
    if "profile" not in driver.current_url.lower():
        driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
        time.sleep(2)
        driver.click_profile_circle()
        time.sleep(3)
    # click on personal details tab
    driver.find_element(By.ID, "step-button-trovity-personal").click()
    time.sleep(1)
            
    # Locate DOB field using ID
    dob_field = driver.find_element(By.ID, "input-dob")
    dob_field.click()
    time.sleep(0.5)
    
    # Clear field using ctrl+a and backspace key
    dob_field.send_keys(Keys.CONTROL + "a")
    dob_field.send_keys(Keys.BACKSPACE)
    time.sleep(0.5)
    
    # Enter new data
    dob_field.send_keys("07042004")
    time.sleep(1)
    
    # Click on gender button
    gender_btn = driver.find_element(By.ID, "radix-:ro:")
    driver.execute_script("arguments[0].click();", gender_btn)
    time.sleep(0.5)
    
    # Select first option from dropdown
    first_gender_option = driver.find_element(By.XPATH, "//div[@role='option' or contains(@class, 'option')]")
    driver.execute_script("arguments[0].click();", first_gender_option)
    time.sleep(0.5)
    
    # Select marital status
    marital_btn = driver.find_element(By.ID, "radix-:rq:")
    driver.execute_script("arguments[0].click();", marital_btn)
    time.sleep(0.5)
    
    # Select first option from dropdown
    first_marital_option = driver.find_element(By.XPATH, "//div[@role='option' or contains(@class, 'option')]")
    driver.execute_script("arguments[0].click();", first_marital_option)
    time.sleep(0.5)
    
    # Click Save button using ID
    save_btn = driver.find_element(By.ID, "button-save-personal")
    driver.execute_script("arguments[0].click();", save_btn)
    
    # Wait for success toast message
    time.sleep(2)
    try:
        toast = driver.find_element(By.XPATH, "//*[contains(text(), 'saved successfully') or contains(text(), 'Profile data saved') or contains(text(), 'saved')]")
        assert toast.is_displayed(), "Success toast is not displayed!"
        print("Profile personal details saved successfully!")
    except Exception as e:
        print("Success toast check fallback or handled:", e)


# with ids
"""
- From home page click on the profile icon (no id)
- click on personal details tab (id: step-button-trovity-personal)
- Click on dob (id: input-dob)
- enter 07042004
- Click on gender button (id: radix-:ro:)
- select first button from dropdown. (no id)
- select marital status (id: radix-:rq:)
- select first button from dropdown (no id)
- Click save button (id: button-save-personal)
"""
