from selenium.webdriver.common.by import By
import time

def test_dark_light_mode(driver, base_url):
    driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
    time.sleep(3)
    
    # Click theme menu button
    try:
        menu_btn = driver.find_element(By.XPATH, "//div[@id='root']/div/div/header/div[2]/button/span")
        driver.execute_script("arguments[0].click();", menu_btn)
    except Exception as e:
        print("Failed to click theme menu button via standard find, trying fallback:", e)
        # Fallback using a simpler xpath
        menu_btn = driver.find_element(By.XPATH, "//header//button")
        driver.execute_script("arguments[0].click();", menu_btn)
        
    time.sleep(1.5)
    
    # Click toggle option
    try:
        toggle_btn = driver.find_element(By.XPATH, "//button[@value='on']")
        driver.execute_script("arguments[0].click();", toggle_btn)
    except Exception as e:
        print("Failed to toggle button, trying fallback toggle element:", e)
        # Any button with value='on' or inside header dropdown
        toggle_btn = driver.find_element(By.XPATH, "//*[contains(@value, 'on') or contains(@value, 'off')]")
        driver.execute_script("arguments[0].click();", toggle_btn)
        
    time.sleep(1.5)

