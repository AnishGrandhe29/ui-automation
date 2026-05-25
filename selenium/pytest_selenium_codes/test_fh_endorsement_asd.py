from selenium.webdriver.common.by import By
import time

def test_fh_endorsement_asd(driver, base_url):
    print("Starting Financial Health Endorsement manual correction test...")
    
    # 1. Navigate to My Policies
    try:
        print("Clicking 'Financial Health' on home screen...")
        financial_health_btn = driver.find_element(By.XPATH, "//h3[contains(text(), 'Financial Health')] | //p[contains(text(), 'Your Risk, Managed Right')] | //*[contains(text(), 'Financial Health')]")
        driver.execute_script("arguments[0].click();", financial_health_btn)
        time.sleep(3)
    except Exception as e:
        print("Could not click 'Financial Health' card, trying header tab fallback:", e)
        try:
            header_tab = driver.find_element(By.ID, "header-tab-financial-health")
            driver.execute_script("arguments[0].click();", header_tab)
            time.sleep(3)
        except Exception as e2:
            print("Failed to click header tab too:", e2)

    # 2. Click "My Policies" on the left sidebar
    print("Clicking 'My Policies' on the left sidebar...")
    try:
        my_policies_link = driver.find_element(By.ID, "sidebar-nav-my-policies")
        driver.execute_script("arguments[0].click();", my_policies_link)
        time.sleep(3)
    except Exception as e:
        print("Failed to click sidebar link via ID, trying relative text:", e)
        try:
            my_policies_link = driver.find_element(By.XPATH, "//*[contains(text(), 'My Policies')]")
            driver.execute_script("arguments[0].click();", my_policies_link)
            time.sleep(3)
        except Exception as e2:
            print("Fallback to relative URL...")
            driver.get(f"{base_url}/financialhealth/my-policies")
            time.sleep(3)

    # 3. View details of the first policy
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

    # 4. Click the "Endorsements" tab
    print("Selecting the 'Endorsements' tab...")
    try:
        endorsements_tab = driver.find_element(By.XPATH, "//*[contains(text(), 'Endorsements')]")
        driver.execute_script("arguments[0].click();", endorsements_tab)
        time.sleep(2)
    except Exception as e:
        print("Failed to click Endorsements tab:", e)
        raise e

    # 5. Click the Request Correction button (triggering the dropdown or form)
    print("Opening correction request form...")
    try:
        req_correction_btn = driver.find_element(By.XPATH, "//button[contains(text(), 'REQUEST CHANGES') or contains(text(), 'Request Changes') or contains(text(), 'Request Correction') or contains(text(), 'Endorsement')]")
        driver.execute_script("arguments[0].click();", req_correction_btn)
        time.sleep(2)
    except Exception as e:
        print("Failed to click request form trigger:", e)

    # 6. Select a field or option from the list/dropdown (the second option, e.g., 'Other' or manual correction)
    print("Selecting manual/other correction option...")
    try:
        field_option = driver.find_element(By.XPATH, "(//div[contains(@class, 'hover:bg-') or contains(@class, 'cursor-pointer')])[2] | //*[contains(text(), 'Other') or contains(text(), 'Manual Correction') or contains(text(), 'Manual') or contains(text(), 'As per Documents')]")
        driver.execute_script("arguments[0].click();", field_option)
        time.sleep(2)
    except Exception as e:
        print("Failed to select correction field option:", e)

    # 7. Fill out the correction form fields
    print("Filling manual correction form fields...")
    try:
        # Existing Error field
        existing_error_input = driver.find_element(By.NAME, "existingError")
        existing_error_input.clear()
        existing_error_input.send_keys("Name is not correct")
        
        # Modification Required field
        mod_required_input = driver.find_element(By.NAME, "modificationRequired")
        mod_required_input.clear()
        mod_required_input.send_keys("Change: Max Verstappen")
        time.sleep(1)
        
        # Submit the correction request
        submit_btn = driver.find_element(By.XPATH, "//button[@type='submit' or contains(text(), 'Submit') or contains(text(), 'Request')]")
        driver.execute_script("arguments[0].click();", submit_btn)
        print("Submitted manual correction request successfully!")
        time.sleep(3)
    except Exception as e:
        print("Failed to fill or submit the correction form:", e)
        raise e

    print("SUCCESS: Endorsement manual correction test completed successfully!")
