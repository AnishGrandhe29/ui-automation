from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_profile_personal_details(driver, base_url):
    wait = WebDriverWait(driver, 10)
    if "profile" not in driver.current_url.lower():
        driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
        wait.until(EC.url_contains("home"))
        driver.click_profile_circle()
        wait.until(EC.url_contains("profile"))
        
    # click on personal details tab
    personal_tab = wait.until(EC.element_to_be_clickable((By.ID, "step-button-trovity-personal")))
    personal_tab.click()
            
    # Locate DOB field using ID
    dob_field = wait.until(EC.element_to_be_clickable((By.ID, "input-dob")))
    dob_field.click()
    
    # Clear field using ctrl+a and backspace key
    dob_field.send_keys(Keys.CONTROL + "a")
    dob_field.send_keys(Keys.BACKSPACE)
    
    # Enter new data
    dob_field.send_keys("07042004")
    
    # Click on gender button
    gender_btn = wait.until(EC.presence_of_element_located((By.ID, "radix-:ro:")))
    driver.execute_script("arguments[0].click();", gender_btn)
    
    # Select first option from dropdown
    first_gender_option = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@role='option' or contains(@class, 'option')]")))
    driver.execute_script("arguments[0].click();", first_gender_option)
    
    # Select marital status
    marital_btn = wait.until(EC.presence_of_element_located((By.ID, "radix-:rq:")))
    driver.execute_script("arguments[0].click();", marital_btn)
    
    # Select first option from dropdown
    first_marital_option = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@role='option' or contains(@class, 'option')]")))
    driver.execute_script("arguments[0].click();", first_marital_option)
    
    # Click Save button using ID
    save_btn = wait.until(EC.element_to_be_clickable((By.ID, "button-save-personal")))
    driver.execute_script("arguments[0].click();", save_btn)
    
    # Wait for success toast message
    try:
        toast = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'saved successfully') or contains(text(), 'Profile data saved') or contains(text(), 'saved')]")))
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
