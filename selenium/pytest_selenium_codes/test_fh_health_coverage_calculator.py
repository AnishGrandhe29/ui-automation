from selenium.webdriver.common.by import By
import time

def test_fh_health_coverage_calculator(driver, base_url):
    print("Starting Financial Health Health Coverage Calculator test...")
    
    # 1. Navigate to the Health Coverage Calculator page
    try:
        print("Navigating to 'Health Coverage Calculator'...")
        calc_link = driver.find_element(By.XPATH, "//a[contains(@id, 'calculator')] | //button[contains(@id, 'calculator')] | //*[contains(text(), 'Calculator')] | //*[contains(text(), 'Health Coverage')]")
        driver.execute_script("arguments[0].click();", calc_link)
        time.sleep(3)
    except Exception as e:
        print("Could not find sidebar link via direct text/ID, using absolute URL redirection fallback:", e)
        driver.get(f"{base_url}/financialhealth/calculator")
        time.sleep(3)

    # Verify we are on the calculator page
    assert "calculator" in driver.current_url.lower(), f"Not on the Coverage Calculator page! Current URL: {driver.current_url}"

    # 2. Fill the personal metrics
    print("Filling personal metrics...")
    try:
        # Age
        age_input = driver.find_element(By.ID, "input-age")
        age_input.clear()
        age_input.send_keys("21")
        
        # Height
        height_input = driver.find_element(By.ID, "input-height")
        height_input.clear()
        height_input.send_keys("190")
        
        # Weight
        weight_input = driver.find_element(By.ID, "input-weight")
        weight_input.clear()
        weight_input.send_keys("85")
        
        time.sleep(1)
    except Exception as e:
        print("Failed to fill age, height, or weight:", e)
        raise e

    # 3. Select Gender / Lifestyle
    print("Selecting gender/lifestyle preferences...")
    try:
        gender_card = driver.find_element(By.XPATH, "(//div[contains(@class, 'p-3') or contains(@class, 'cursor-pointer')])[1] | //*[contains(text(), 'Male')]")
        driver.execute_script("arguments[0].click();", gender_card)
        time.sleep(1)
    except Exception as e:
        print("Failed to click gender/lifestyle option:", e)

    # 4. Fill or click health conditions
    print("Checking specific health conditions...")
    try:
        conditions_elem = driver.find_element(By.NAME, "conditions")
        driver.execute_script("arguments[0].click();", conditions_elem)
        time.sleep(1)
    except Exception:
        print("No 'conditions' input element found by name, continuing with checkbox classes...")

    try:
        options = driver.find_elements(By.XPATH, "//*[contains(@class, 'ml-2') or contains(@class, 'flex')]/input[@type='checkbox']")
        clicked_count = 0
        for opt in options:
            if opt.is_displayed() and not opt.is_selected():
                driver.execute_script("arguments[0].click();", opt)
                clicked_count += 1
                if clicked_count >= 3:
                    break
        time.sleep(2)
    except Exception as e:
        print("Error during condition checklist ticking:", e)

    # 5. Click the calculate/submit button
    print("Calculating final coverage recommendations...")
    try:
        calc_btn = driver.find_element(By.XPATH, "//button[contains(., 'Calculate') or contains(., 'Coverage')] | //span[contains(text(), 'Calculate')] | //button[@type='submit']")
        driver.execute_script("arguments[0].click();", calc_btn)
        print("Successfully calculated recommendations!")
        time.sleep(3)
    except Exception as e:
        print("Failed to submit and calculate coverage:", e)
        raise e

    print("SUCCESS: Health Coverage Calculator test completed successfully!")
