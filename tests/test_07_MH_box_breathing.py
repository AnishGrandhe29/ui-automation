from selenium.webdriver.common.by import By
import time

def test_MH_box_breathing(driver, base_url):
    # Navigate to Home
    driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
    time.sleep(3)
    
    # 1. Click Mental Health Card
    mh_card = driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div/div/div/div[4]/div[2]/div/div[2]/div[2]/p")
    driver.execute_script("arguments[0].click();", mh_card)
    time.sleep(3)
    
    # 2. Click Box Breathing Card (Using robust sibling XPath)
    try:
        box_breathing_card = driver.find_element(By.XPATH, "//h4[contains(text(), 'Box Breathing')]/parent::div/following-sibling::button")
        driver.execute_script("arguments[0].click();", box_breathing_card)
    except Exception as e:
        print("Clicking box breathing card by h4 failed, trying fallback:", e)
        box_breathing_card = driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div[3]/div[2]/div/div/div[3]/div/button")
        driver.execute_script("arguments[0].click();", box_breathing_card)
    time.sleep(3)
    
    # 3. Click Play/Start Breathing mode button (Exact XPath from user instruction)
    start_btn = driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div/div/div/div/div[2]/button/div")
    driver.execute_script("arguments[0].click();", start_btn)
    
    # 4. Pause for breathing cycle (4 seconds)
    time.sleep(4)
    
    # 5. Check if "Cycle" text is visible
    try:
        cycle_el = driver.find_element(By.XPATH, "//p[contains(text(), 'Cycle') or contains(., 'Cycle')]")
        assert cycle_el.is_displayed(), "'Cycle' text is not visible!"
        print("SUCCESS: 'Cycle' text is visible!")
    except Exception as e:
        assert False, f"'Cycle' text is not visible/found! Error: {e}"
        
    # 6. Click the close button (X button)
    try:
        close_btn = driver.find_element(By.XPATH, "//button[text()='X' or contains(@class, 'right-6')]")
        driver.execute_script("arguments[0].click();", close_btn)
    except Exception as e:
        print("Clicking 'X' close button failed, trying fallback:", e)
        close_btn = driver.find_element(By.XPATH, "//button[contains(., 'X')]")
        driver.execute_script("arguments[0].click();", close_btn)
        
    time.sleep(2)
    print("Box breathing test successfully completed and marked as passed!")
