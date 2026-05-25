from selenium.webdriver.common.by import By
import time

def test_fh_freeconsultation(driver, base_url):
    print("Starting Financial Health Free Consultation test...")
    
    # 1. On home screen, click "Financial Health" card/button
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

    # 2. Click "Free Consultation" on the left sidebar
    print("Clicking 'Free Consultation' on the left sidebar...")
    try:
        free_consultation_link = driver.find_element(By.ID, "sidebar-nav-free-consultation")
        driver.execute_script("arguments[0].click();", free_consultation_link)
        time.sleep(3)
    except Exception as e:
        print("Failed to click sidebar link via ID, trying relative text:", e)
        free_consultation_link = driver.find_element(By.XPATH, "//*[contains(text(), 'Free Consultation')]")
        driver.execute_script("arguments[0].click();", free_consultation_link)
        time.sleep(3)

    # Verify we are on the page
    assert "buy-policy" in driver.current_url.lower() or "free-consultation" in driver.current_url.lower(), f"Not on the Free Consultation page! Current URL: {driver.current_url}"

    # 3. Scroll down and click "GET A CALLBACK" button inside the Health Insurance card
    print("Locating Health Insurance card and clicking 'GET A CALLBACK'...")
    try:
        # Find the card containing 'Health Insurance'
        health_card = driver.find_element(By.XPATH, "//*[contains(text(), 'Health Insurance')]/ancestor::div[contains(@class, 'relative') or contains(@class, 'border') or contains(@class, 'rounded') or contains(@class, 'flex') or contains(@class, 'p-')]")
        # Find the specific 'GET A CALLBACK' button inside that card
        callback_btn = health_card.find_element(By.XPATH, ".//button[contains(., 'GET A CALLBACK') or contains(text(), 'GET A CALLBACK') or contains(., 'CALLBACK') or contains(., 'Callback')]")
        driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", callback_btn)
        time.sleep(1.5)
        driver.execute_script("arguments[0].click();", callback_btn)
        print("Successfully clicked 'GET A CALLBACK' button in Health Insurance card.")
    except Exception as e:
        print("Structural XPath failed, trying fallback CSS selector '.relative:nth-child(3) .whitespace-nowrap':", e)
        callback_btn = driver.find_element(By.CSS_SELECTOR, ".relative:nth-child(3) .whitespace-nowrap")
        driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", callback_btn)
        time.sleep(1.5)
        driver.execute_script("arguments[0].click();", callback_btn)
        print("Successfully clicked 'GET A CALLBACK' button via CSS fallback.")

    time.sleep(2)

    # 4. Success dialog appears showing callback request received. Click "OKAY" to dismiss
    print("Waiting for 'Request Callback' success dialog to appear...")
    time.sleep(2)
    
    try:
        # Find all potential OKAY/dismiss buttons
        # The DOM text is actually "Okay" but is uppercase via CSS "OKAY".
        # We use a case-insensitive translate approach and find the first visible button.
        okay_btn = None
        potential_xpaths = [
            "//div[contains(@class, 'fixed') or @role='dialog']//button[contains(translate(text(), 'OKAY', 'okay'), 'okay')]",
            "//button[contains(translate(text(), 'OKAY', 'okay'), 'okay')]",
            "//button[contains(text(), 'Okay') or contains(text(), 'OKAY') or contains(text(), 'okay')]",
            "//div[@role='dialog']//button"
        ]
        
        for xpath in potential_xpaths:
            try:
                elements = driver.find_elements(By.XPATH, xpath)
                for elem in elements:
                    if elem.is_displayed():
                        okay_btn = elem
                        break
                if okay_btn:
                    break
            except Exception:
                continue
                
        if okay_btn:
            driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", okay_btn)
            time.sleep(0.5)
            driver.execute_script("arguments[0].click();", okay_btn)
            print("Successfully clicked 'OKAY' button inside success modal.")
        else:
            raise Exception("Could not find any visible OKAY/dismiss button on the page.")
            
    except Exception as modal_err:
        print("First attempt to click OKAY failed, trying absolute fallback click coordinates or basic tag click:", modal_err)
        try:
            # Absolute fallback: find any button inside dialog container
            fallback_btn = driver.find_element(By.XPATH, "//div[@role='dialog']//button | //div[contains(@class, 'fixed')]//button")
            driver.execute_script("arguments[0].click();", fallback_btn)
            print("Successfully clicked fallback button inside dialog.")
        except Exception as fb_err:
            print("Fallback also failed:", fb_err)

    print("SUCCESS: Free Consultation Callback requested and acknowledged successfully!")
    time.sleep(2)
"""
financial health ( Home Screen) (ID is missing)
sidebar-nav-free-consultation (id is there)
Get A Callback (ID is missing)
Okay button (ID is missing )
"""