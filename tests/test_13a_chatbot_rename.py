from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

def test_chatbot_rename(driver, base_url):
   
    # Locate the scrollable container
    container_xpath = "//*[contains(@class, 'flex-1') and contains(@class, 'overflow-y-auto') and contains(@class, 'bg-[var(--muted-color)]')]"
    container = driver.find_element(By.XPATH, container_xpath)
    
    # Find the first div 'group relative flex items-center'
    first_session_div = container.find_element(By.XPATH, ".//div[contains(@class, 'group') and contains(@class, 'relative') and contains(@class, 'flex') and contains(@class, 'items-center')]")
    
    # Click the main session button first to make it active and show the three dots
    try:
        session_btn = first_session_div.find_element(By.XPATH, ".//button[contains(@class, 'text-left') or @title]")
        driver.execute_script("arguments[0].click();", session_btn)
    except Exception as e:
        print("Failed to click main session button:", e)
    time.sleep(1)
    
    # Find 'Session options' button and click it
    session_options_btn = first_session_div.find_element(By.XPATH, ".//button[@aria-label='Session options' or contains(@id, 'radix-')]")
    driver.execute_script("arguments[0].click();", session_options_btn)
    time.sleep(1)
    
    # Find 'Rename' option (div with role='menuitem') and click it
    rename_option = driver.find_element(By.XPATH, "//div[@role='menuitem' and contains(., 'Rename')]")
    driver.execute_script("arguments[0].click();", rename_option)
    time.sleep(1)
    
    # Find the newly rendered input element inside the first session div
    input_field = first_session_div.find_element(By.XPATH, ".//input")
    input_field.click()
    time.sleep(0.5)
    
    # Clear using backspace
    for _ in range(50):
        input_field.send_keys(Keys.BACKSPACE)
    time.sleep(0.5)
    
    # Type 'health inquiry' and hit Enter
    input_field.send_keys("health inquiry")
    time.sleep(0.5)
    input_field.send_keys(Keys.ENTER)
    
    print("Renamed session to 'health inquiry'. Pausing for 2 seconds...")
    time.sleep(2)
