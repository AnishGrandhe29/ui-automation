from selenium.webdriver.common.by import By
import time

def test_chatbot_new_chat(driver, base_url):
    print("Starting new chat test directly from the current chatbot screen...")
    time.sleep(1)
    
    # Directly click the 'Start a New Chat' button from the current active chatbot screen
    try:
        new_chat_btn = driver.find_element(By.XPATH, "//button[contains(text(), 'Start a New Chat') or contains(., 'Start a New Chat')]")
        driver.execute_script("arguments[0].click();", new_chat_btn)
    except Exception:
        new_chat_btn = driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div/aside/div/button")
        driver.execute_script("arguments[0].click();", new_chat_btn)
        
    print("Clicked Start a New Chat button. Waiting 2 seconds...")
    time.sleep(2)
    
    # Check if 'Try asking' is visible inside the correct class container
    try:
        try_asking_container = driver.find_element(By.CSS_SELECTOR, "div.md\\:flex.hidden.flex-wrap.gap-3.justify-start.items-center.px-4.mt-1")
    except Exception:
        try_asking_container = driver.find_element(By.XPATH, "//*[contains(@class, 'flex-wrap') and contains(@class, 'justify-start') and contains(., 'Try asking')]")
        
    container_text = try_asking_container.text or try_asking_container.get_attribute("innerText")
    print(f"New chat container text: {container_text}")
    
    assert "Try asking" in container_text, f"'Try asking' words not visible in container! Got: {container_text}"
    print("SUCCESS: 'Try asking' is successfully displayed inside the expected container class!")
