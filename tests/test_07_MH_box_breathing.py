from selenium.webdriver.common.by import By
import time

def test_MH_box_breathing(driver, base_url):
    # Navigate to Home
    driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
    time.sleep(3)
    
    # Click Mental Health Card
    mh_card = driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div/div/div/div[4]/div[2]/div/div[2]/div[2]/p")
    driver.execute_script("arguments[0].click();", mh_card)
    time.sleep(3)
    
    # Click Box Breathing start button (Using robust sibling XPath)
    try:
        box_breathing_card = driver.find_element(By.XPATH, "//h4[contains(text(), 'Box Breathing')]/parent::div/following-sibling::button")
        driver.execute_script("arguments[0].click();", box_breathing_card)
    except Exception as e:
        print("Clicking box breathing card by h4 failed, trying fallback:", e)
        box_breathing_card = driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div[3]/div[2]/div/div/div[3]/div/button")
        driver.execute_script("arguments[0].click();", box_breathing_card)
    time.sleep(3)
    
    # Select Breathing mode button using ID
    start_btn = driver.find_element(By.ID, "box-breathing-quick-calm-btn")
    driver.execute_script("arguments[0].click();", start_btn)
    
    # Pause for breathing cycle (4 seconds)
    time.sleep(4)
    
    # Check if "Cycle" text is visible
    try:
        cycle_el = driver.find_element(By.XPATH, "//p[contains(text(), 'Cycle') or contains(., 'Cycle')]")
        assert cycle_el.is_displayed(), "'Cycle' text is not visible!"
        print("SUCCESS: 'Cycle' text is visible!")
    except Exception as e:
        assert False, f"'Cycle' text is not visible/found! Error: {e}"
        
    # Click the close button (X button) using ID
    close_btn = driver.find_element(By.ID, "box-breathing-close-btn")
    driver.execute_script("arguments[0].click();", close_btn)
    
    # Click kill anyway button
    driver.find_element(By.ID, "box-breathing-kill-anyway-btn").click()
    print("Box breathing test successfully completed and marked as passed!")


# with ids
"""
- Click on mental health card (no id)
- Click on start box breathing button (wrong id)
- Select mode for box breathing (id: box-breathing-quick-calm-btn)
- Click x button to close (id: box-breathing-close-btn)
- Click kill anyway button (id: box-breathing-kill-anyway-btn)
"""