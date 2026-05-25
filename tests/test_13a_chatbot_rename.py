from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

def test_chatbot_rename(driver, base_url):
   
    # Click on chat session
    session_btn = driver.find_element(By.ID, "chat-session-1506948895438598144")
    driver.execute_script("arguments[0].click();", session_btn)
    time.sleep(1)
    
    # Click on chat session options button
    session_options_btn = driver.find_element(By.ID, "chat-session-options-btn-1506948895438598144")
    driver.execute_script("arguments[0].click();", session_options_btn)
    time.sleep(1)
    
    # Click on chat rename button
    rename_option = driver.find_element(By.ID, "chat-session-rename-btn-1506948895438598144")
    driver.execute_script("arguments[0].click();", rename_option)
    time.sleep(1)
    
    # Click on chat rename button (id for input field)
    input_field = driver.find_element(By.ID, "chat-session-rename-input-btn-1506948895438598144")
    input_field.click()
    time.sleep(0.5)
    
    # Clear using backspace
    for _ in range(50):
        input_field.send_keys(Keys.BACKSPACE)
    time.sleep(0.5)
    
    # Type "rename test" and press keyboard enter key.
    input_field.send_keys("rename test")
    time.sleep(0.5)
    input_field.send_keys(Keys.ENTER)
    
    print("Renamed session to 'rename test'. Pausing for 2 seconds...")
    time.sleep(2)


# with ids
"""
- Click on chat session (id: chat-session-1506948895438598144)
- Click on chat session options button (id: chat-session-options-btn-1506948895438598144)
- Click on chat rename button (id: chat-session-rename-btn-1506948895438598144)
- Click on chat rename button (id: chat-session-rename-input-btn-1506948895438598144)
- Type "rename test" and press keyboard enter key.
"""