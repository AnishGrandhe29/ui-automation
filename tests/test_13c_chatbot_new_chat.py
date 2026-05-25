from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def test_chatbot_new_chat(driver, base_url):
    wait = WebDriverWait(driver, 20)

    print("Starting new chat test directly from the current chatbot screen...")
    if "chatbot" not in driver.current_url.lower():
        driver.get("https://apps-dev.callmeooo.com/callmeooo/chatbot")
        time.sleep(3)
    
    # Directly click the 'Start a New Chat' button from the current active chatbot screen
    try:
        new_chat_btn = wait.until(EC.element_to_be_clickable((By.ID, "chat-new-chat-btn")))
        driver.execute_script("arguments[0].click();", new_chat_btn)
    except Exception:
        new_chat_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Start a New Chat') or contains(., 'Start a New Chat')]")))
        driver.execute_script("arguments[0].click();", new_chat_btn)
        
    print("Clicked Start a New Chat button. Waiting 2 seconds...")
    time.sleep(2)
    
    # Check if 'Try asking' is visible inside the correct class container
    try:
        try_asking_container = wait.until(EC.presence_of_element_located((By.ID, "chat-try-asking-container")))
    except Exception:
        try_asking_container = wait.until(EC.presence_of_element_located((By.XPATH, "//*[contains(@class, 'flex-wrap') and contains(@class, 'justify-start') and contains(., 'Try asking')]")))
        
    container_text = try_asking_container.text or try_asking_container.get_attribute("innerText")
    print(f"New chat container text: {container_text}")
    
    assert "Try asking" in container_text, f"'Try asking' words not visible in container! Got: {container_text}"
    print("SUCCESS: 'Try asking' is successfully displayed inside the expected container class!")
