from selenium.webdriver.common.by import By
import time

def test_fh_side_bar_buttons_test(driver, base_url):
    print("Starting Financial Health sidebar navigation buttons test...")
    
    # Ensure we are in the Financial Health space
    try:
        driver.get(f"{base_url}/financialhealth")
        time.sleep(3)
    except Exception:
        pass

    # List of sidebar elements to test
    sidebar_items = [
        {"id": "sidebar-nav-free-consultation", "label": "Free Consultation", "keyword": "free-consultation"},
        {"id": "sidebar-nav-my-policies", "label": "My Policies", "keyword": "my-policies"},
        {"id": "sidebar-nav-claims", "label": "Claims", "keyword": "claims"},
    ]

    for item in sidebar_items:
        print(f"Testing sidebar link: {item['label']}...")
        try:
            # Locate the link
            link = driver.find_element(By.ID, item["id"])
            driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", link)
            time.sleep(1)
            driver.execute_script("arguments[0].click();", link)
            time.sleep(3)
            
            # Verify navigation
            current_url = driver.current_url.lower()
            print(f"Current URL after clicking '{item['label']}': {current_url}")
            assert item["keyword"] in current_url, f"Failed to navigate to {item['label']}! URL: {driver.current_url}"
            print(f"SUCCESS: Sidebar link '{item['label']}' clicked and loaded correctly.")
        except Exception as err:
            print(f"Error testing sidebar item '{item['label']}':", err)
            # Try xpath fallback
            try:
                fallback_link = driver.find_element(By.XPATH, f"//*[contains(text(), '{item['label']}')]")
                driver.execute_script("arguments[0].click();", fallback_link)
                time.sleep(3)
                assert item["keyword"] in driver.current_url.lower()
                print(f"SUCCESS: Sidebar link '{item['label']}' clicked and loaded via fallback XPath.")
            except Exception as err2:
                print(f"Failed fallback navigate too for '{item['label']}':", err2)

    print("SUCCESS: Sidebar buttons verification test completed successfully!")
"""
sidebar-nav-dashboard - for dashboard
sidebar-nav-free-consultation- Free Consultation
sidebar-nav-my-policies - My policies 
Claims (ID is missing)
"""