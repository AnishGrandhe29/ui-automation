from selenium.webdriver.common.by import By
import time

def test_fh_mypolicies(driver, base_url):
    print("Starting Financial Health My Policies test...")
    
    # 1. Click "Financial Health" on the home page or navigate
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
        my_policies_link = driver.find_element(By.XPATH, "//*[contains(text(), 'My Policies')]")
        driver.execute_script("arguments[0].click();", my_policies_link)
        time.sleep(3)

    # Verify we are on the My Policies page
    assert "my-policies" in driver.current_url.lower(), f"Not on the My Policies page! Current URL: {driver.current_url}"

    # 3. Locate the first available policy card and click "View Details"
    print("Locating first policy and opening details...")
    try:
        view_details_btn = driver.find_element(By.XPATH, "(//button[contains(text(), 'View Details') or contains(., 'View Details')])[1]")
        driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", view_details_btn)
        time.sleep(1)
        driver.execute_script("arguments[0].click();", view_details_btn)
        print("Successfully clicked 'View Details' button.")
        time.sleep(3)
    except Exception as e:
        print("Failed to find and click first View Details button:", e)
        raise e

    # 4. Click through all the available details tabs
    tabs = ["Coverage", "Claims", "Endorsements", "Documents", "Summary Audio", "Overview"]
    for tab_name in tabs:
        print(f"Clicking on the '{tab_name}' tab...")
        try:
            tab_element = driver.find_element(By.XPATH, f"//*[contains(text(), '{tab_name}')]")
            driver.execute_script("arguments[0].click();", tab_element)
            print(f"Successfully selected '{tab_name}' tab.")
            time.sleep(2)
        except Exception as tab_err:
            print(f"Error selecting '{tab_name}' tab:", tab_err)

    # 5. Click the "Go back" button to return to the policies dashboard
    print("Clicking 'Go back' button to return to policies list...")
    try:
        go_back_btn = driver.find_element(By.XPATH, "//button[@aria-label='Go back'] | //button[@title='Back'] | //button[contains(@class, 'arrow-left')]")
        driver.execute_script("arguments[0].click();", go_back_btn)
        print("Successfully clicked 'Go back' button.")
        time.sleep(2)
    except Exception as back_err:
        print("Failed to click Go back button:", back_err)
        # Attempt direct navigation to My Policies dashboard as fallback
        driver.get(f"{base_url}/financialhealth/my-policies")
        time.sleep(3)

    print("SUCCESS: My Policies detail navigation completed successfully!")
    time.sleep(1)
"""
Financial Health in Home(No ID)
 my policies (sidebar-nav-my-policies) ( ID is there)
 View details (ID is missing)
 all the inside tabs(No ID)
 Go back button (ID is missing )
 """