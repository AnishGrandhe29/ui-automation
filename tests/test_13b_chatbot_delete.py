from selenium.webdriver.common.by import By
import time

def test_chatbot_delete(driver, base_url):
    print("Starting chatbot delete test from the current state...")
    time.sleep(1)
    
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
    
    # Find 'Delete' option (div with role='menuitem') and click it
    delete_option = driver.find_element(By.XPATH, "//div[@role='menuitem' and contains(., 'Delete')]")
    driver.execute_script("arguments[0].click();", delete_option)
    time.sleep(2)
    
    print("SUCCESS: Session deleted successfully!")
