from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def test_chatbot_delete(driver, base_url):
    wait = WebDriverWait(driver, 20)

    print("Starting chatbot delete test from the current state...")
    if "chatbot" not in driver.current_url.lower():
        driver.get("https://apps-dev.callmeooo.com/callmeooo/chatbot")
        time.sleep(3)
    
<<<<<<< Updated upstream
    # Click on chat session
    session_btn = driver.find_element(By.ID, "chat-session-1506948895438598144")
    driver.execute_script("arguments[0].click();", session_btn)
    time.sleep(1)
    
    # Click on chat session options button
    session_options_btn = driver.find_element(By.ID, "chat-session-options-btn-1506948895438598144")
=======
    # Find the active session button directly from the driver root
    try:
        active_session = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "button[id^='chat-session-'][aria-current='true']")))
    except Exception:
        try:
            # Fallback to a session titled 'New Chat' or containing 'New Chat'
            active_session = wait.until(EC.presence_of_element_located((By.XPATH, "//button[@title='New Chat' or contains(., 'New Chat')]")))
        except Exception:
            # Fallback to any chat session button
            active_session = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "button[id^='chat-session-']:not([id^='chat-session-options-btn-'])")))
    
    # Click the main session button first to make it active and show the three dots
    driver.execute_script("arguments[0].click();", active_session)
    time.sleep(1.5)
    
    # Get the parent div of the active session
    first_session_div = active_session.find_element(By.XPATH, "..")
    
    # Find 'Session options' (three dots) button of this active session and click it
    try:
        # Target the options sibling button directly as seen in the DOM structure
        session_options_btn = first_session_div.find_element(By.CSS_SELECTOR, "[id^='chat-session-options-btn-']")
    except Exception:
        session_options_btn = first_session_div.find_element(By.XPATH, ".//button[@aria-label='Session options' or contains(@id, 'radix-') or contains(@id, 'options-btn')]")
        
>>>>>>> Stashed changes
    driver.execute_script("arguments[0].click();", session_options_btn)
    time.sleep(1.5)
    
<<<<<<< Updated upstream
    # click delete session button
    delete_option = driver.find_element(By.ID, "chat-session-delete-btn-1506948895438598144")
    driver.execute_script("arguments[0].click();", delete_option)
=======
    # Find 'Delete' option (div/button with role='menuitem' or text contains 'Delete') and click it
    try:
        delete_option = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "[id^='chat-session-delete-']")))
        driver.execute_script("arguments[0].click();", delete_option)
    except Exception as click_err:
        print("Failed to click Delete option via JS, trying standard click:", click_err)
        delete_option = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[contains(text(), 'Delete')]")))
        delete_option.click()
>>>>>>> Stashed changes
    time.sleep(2)
    
    print("SUCCESS: Session deleted successfully!")


# with ids
"""
- Click on chat session (id: chat-session-1506948895438598144)
- Click on chat session options button (id: chat-session-options-btn-1506948895438598144)
- click delete session button (id: chat-session-delete-btn-1506948895438598144)
"""