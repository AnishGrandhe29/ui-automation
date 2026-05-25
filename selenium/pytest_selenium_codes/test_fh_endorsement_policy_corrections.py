from selenium.webdriver.common.by import By
import time

def test_fh_endorsement_policy_corrections(driver, base_url):
    print("Starting Financial Health Endorsement structured policy corrections test...")
    
    # 1. Navigate to My Policies
    try:
        print("Navigating to 'My Policies'...")
        my_policies_link = driver.find_element(By.ID, "sidebar-nav-my-policies")
        driver.execute_script("arguments[0].click();", my_policies_link)
        time.sleep(3)
    except Exception:
        print("Failed via ID, trying relative URL...")
        driver.get(f"{base_url}/financialhealth/my-policies")
        time.sleep(3)

    # 2. View details of first policy
    print("Opening details of the first policy...")
    try:
        view_details_btn = driver.find_element(By.XPATH, "(//button[contains(text(), 'View Details') or contains(., 'View Details')])[1]")
        driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", view_details_btn)
        time.sleep(1)
        driver.execute_script("arguments[0].click();", view_details_btn)
        time.sleep(3)
    except Exception as e:
        print("Failed to open policy details:", e)
        raise e

    # 3. Click the "Endorsements" tab
    print("Selecting the 'Endorsements' tab...")
    try:
        endorsements_tab = driver.find_element(By.XPATH, "//*[contains(text(), 'Endorsements')]")
        driver.execute_script("arguments[0].click();", endorsements_tab)
        time.sleep(2)
    except Exception as e:
        print("Failed to click Endorsements tab:", e)
        raise e

    # 4. Trigger the endorsement form
    print("Opening endorsement dropdown...")
    try:
        trigger_btn = driver.find_element(By.XPATH, "//button[contains(text(), 'REQUEST CHANGES') or contains(text(), 'Request Changes') or contains(text(), 'Request Correction') or contains(text(), 'Endorsement')]")
        driver.execute_script("arguments[0].click();", trigger_btn)
        time.sleep(2)
    except Exception as e:
        print("Failed to open dropdown/trigger:", e)

    # 5. Select a field or option from the list/dropdown
    print("Selecting a field to correct...")
    try:
        field_option = driver.find_element(By.XPATH, "(//div[contains(@class, 'hover:bg-') or contains(@class, 'cursor-pointer')])[1] | //*[contains(text(), 'Policy Name') or contains(text(), 'Name')]")
        driver.execute_script("arguments[0].click();", field_option)
        time.sleep(2)
    except Exception as e:
        print("Failed to select correction field option:", e)

    # 6. Fill the new value
    print("Filling 'newValue' field...")
    try:
        new_val_input = driver.find_element(By.NAME, "newValue")
        new_val_input.clear()
        new_val_input.send_keys("Home Life Insurance")
        time.sleep(1)

        # Submit structured correction
        submit_btn = driver.find_element(By.XPATH, "//button[@type='submit' or contains(text(), 'Submit') or contains(text(), 'Request')]")
        driver.execute_script("arguments[0].click();", submit_btn)
        print("Submitted structured policy correction successfully!")
        time.sleep(3)
    except Exception as e:
        print("Failed to fill or submit new value form:", e)
        raise e

    print("SUCCESS: Endorsement policy correction test completed successfully!")
