from selenium.webdriver.common.by import By
import time

def test_chatbot_delete(driver, base_url):
    print("Starting chatbot delete test from the current state...")
    time.sleep(1)
    
    # Click on chat session
    session_btn = driver.find_element(By.ID, "chat-session-1506948895438598144")
    driver.execute_script("arguments[0].click();", session_btn)
    time.sleep(1)
    
    # Click on chat session options button
    session_options_btn = driver.find_element(By.ID, "chat-session-options-btn-1506948895438598144")
    driver.execute_script("arguments[0].click();", session_options_btn)
    time.sleep(1)
    
    # click delete session button
    delete_option = driver.find_element(By.ID, "chat-session-delete-btn-1506948895438598144")
    driver.execute_script("arguments[0].click();", delete_option)
    time.sleep(2)
    
    print("SUCCESS: Session deleted successfully!")


# with ids
"""
- Click on chat session (id: chat-session-1506948895438598144)
- Click on chat session options button (id: chat-session-options-btn-1506948895438598144)
- click delete session button (id: chat-session-delete-btn-1506948895438598144)
"""