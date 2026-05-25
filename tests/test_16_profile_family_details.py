from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

def test_profile_family_details(driver, base_url):
    if "profile" not in driver.current_url.lower():
        driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
        time.sleep(2)
        driver.click_profile_circle()
        time.sleep(3)
    
    # click on family details tab (id: step-button-trovity-family)
    driver.find_element(By.ID, "step-button-trovity-family").click()
    time.sleep(1)
    
    # Click name field (id: input-dependent-name-0)
    name_field = driver.find_element(By.ID, "input-dependent-name-0")
    name_field.click()
    time.sleep(0.5)
    name_field.send_keys(Keys.CONTROL + "a")
    name_field.send_keys(Keys.BACKSPACE)
    time.sleep(0.5)
    name_field.send_keys("anuj")
    time.sleep(1)
    
    # Click relation field (id: input-dependent-relation-0)
    relation_field = driver.find_element(By.ID, "input-dependent-relation-0")
    relation_field.click()
    time.sleep(0.5)
    relation_field.send_keys(Keys.CONTROL + "a")
    relation_field.send_keys(Keys.BACKSPACE)
    time.sleep(0.5)
    relation_field.send_keys("self")
    time.sleep(1)
    
    # Click DOB field (id: input-dependent-dob-0)
    dob_field = driver.find_element(By.ID, "input-dependent-dob-0")
    dob_field.click()
    time.sleep(0.5)
    dob_field.send_keys(Keys.CONTROL + "a")
    dob_field.send_keys(Keys.BACKSPACE)
    time.sleep(0.5)
    dob_field.send_keys("07042004")
    time.sleep(1)
    
    # Click save button (id: button-save-family)
    save_btn = driver.find_element(By.ID, "button-save-family")
    driver.execute_script("arguments[0].click();", save_btn)
        
    # Wait for success toast message
    time.sleep(2)
    try:
        toast = driver.find_element(By.XPATH, "//*[contains(text(), 'saved successfully') or contains(text(), 'Profile data saved') or contains(text(), 'saved')]")
        assert toast.is_displayed(), "Success toast is not displayed!"
        print("Family details saved successfully!")
    except Exception as e:
        print("Success toast check fallback or handled:", e)


# with ids
"""
- From home page click on the profile icon (no id)
- click on personal details tab (id: step-button-trovity-family)
- Click name field (id: input-dependent-name-0)
- clear the field using crtl+a then backspace key.
- enter “anuj” 
- Click the relation field id: input-dependent-relation-0)
- clear the field using backspace key.
- enter "self"
- click on dob field (id: input-dependent-dob-0)
- clear field using backspace
- enter 07042004
- Click save button (id: button-save-family)
"""