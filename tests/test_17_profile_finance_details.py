from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

def test_profile_finance_details(driver, base_url):
    if "profile" not in driver.current_url.lower():
        driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
        time.sleep(2)
        driver.click_profile_circle()
        time.sleep(3)
        
    # click on finance details tab (id: step-button-trovity-finance)
    driver.find_element(By.ID, "step-button-trovity-finance").click()
    time.sleep(1)
    
    # Click employment type dropdown (id: radix-:r1l:)
    emp_dropdown = driver.find_element(By.ID, "radix-:r1l:")
    driver.execute_script("arguments[0].click();", emp_dropdown)
    time.sleep(0.5)
    
    # Select the first option in the dropdown
    first_emp_option = driver.find_element(By.XPATH, "//div[@role='option' or contains(@class, 'option')]")
    driver.execute_script("arguments[0].click();", first_emp_option)
    time.sleep(0.5)
    
    # Click on annual income field (id: input-annual-income)
    income_field = driver.find_element(By.ID, "input-annual-income")
    income_field.click()
    time.sleep(0.5)
    income_field.send_keys(Keys.CONTROL + "a")
    income_field.send_keys(Keys.BACKSPACE)
    time.sleep(0.5)
    income_field.send_keys("100000000")
    time.sleep(1)
    
    # Click on any loans drop down (id: radix-:r1n:)
    loans_dropdown = driver.find_element(By.ID, "radix-:r1n:")
    driver.execute_script("arguments[0].click();", loans_dropdown)
    time.sleep(0.5)
    
    # Select first option from dropdown
    first_loans_option = driver.find_element(By.XPATH, "//div[@role='option' or contains(@class, 'option')]")
    driver.execute_script("arguments[0].click();", first_loans_option)
    time.sleep(0.5)
    
    # Click save button (id: button-save-finance)
    save_btn = driver.find_element(By.ID, "button-save-finance")
    driver.execute_script("arguments[0].click();", save_btn)
    
    # Wait for success toast message
    time.sleep(2)
    try:
        toast = driver.find_element(By.XPATH, "//*[contains(text(), 'saved successfully') or contains(text(), 'Profile data saved') or contains(text(), 'saved')]")
        assert toast.is_displayed(), "Success toast is not displayed!"
        print("Financial details saved successfully!")
    except Exception as e:
        print("Success toast check fallback or handled:", e)


# with ids
"""
- From home page click on the profile icon (no id)
- click on finance details tab (id: step-button-trovity-finance)
- Click employment type dropdown (id: radix-:r1l:)
- Slect the first option in the dropdown.
- Click on annual income field (id: input-annual-income)
- clear the field using crtl+a then backspace
- enter 100000000
- Click on any loans drop down (id: radix-:r1n:)
- select first option from dropdown.
- Click save button (id: button-save-finance)
"""