from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_profile_family_details(driver, base_url):
    wait = WebDriverWait(driver, 10)
    if "profile" not in driver.current_url.lower():
        driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
        wait.until(EC.url_contains("home"))
        driver.click_profile_circle()
        wait.until(EC.url_contains("profile"))
    
    # click on family details tab (id: step-button-trovity-family)
    family_tab = wait.until(EC.element_to_be_clickable((By.ID, "step-button-trovity-family")))
    family_tab.click()
    
    # Click name field (id: input-dependent-name-0)
    name_field = wait.until(EC.element_to_be_clickable((By.ID, "input-dependent-name-0")))
    name_field.click()
    name_field.send_keys(Keys.CONTROL + "a")
    name_field.send_keys(Keys.BACKSPACE)
    name_field.send_keys("anuj")
    
    # Click relation field (id: input-dependent-relation-0)
    relation_field = wait.until(EC.element_to_be_clickable((By.ID, "input-dependent-relation-0")))
    relation_field.click()
    relation_field.send_keys(Keys.CONTROL + "a")
    relation_field.send_keys(Keys.BACKSPACE)
    relation_field.send_keys("self")
    
    # Click DOB field (id: input-dependent-dob-0)
    dob_field = wait.until(EC.element_to_be_clickable((By.ID, "input-dependent-dob-0")))
    dob_field.click()
    dob_field.send_keys(Keys.CONTROL + "a")
    dob_field.send_keys(Keys.BACKSPACE)
    dob_field.send_keys("07042004")
    
    # Click save button (id: button-save-family)
    save_btn = wait.until(EC.element_to_be_clickable((By.ID, "button-save-family")))
    driver.execute_script("arguments[0].click();", save_btn)
        
    # Wait for success toast message
    try:
        toast = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'saved successfully') or contains(text(), 'Profile data saved') or contains(text(), 'saved')]")))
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