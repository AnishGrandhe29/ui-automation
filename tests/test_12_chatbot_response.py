from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

def test_chatbot_response(driver, base_url):
    # Navigate to Home
    driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
    time.sleep(3)
    
    # 1. Click Chatbot Assist card on Home
    try:
        assistant_card = driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/section/div[2]/div/button")
        driver.execute_script("arguments[0].click();", assistant_card)
    except Exception as e:
        print("Clicking chatbot assistant card fallback:", e)
        assistant_card = driver.find_element(By.XPATH, "//*[contains(text(), 'Chat with') or contains(text(), 'Assistant')]")
        driver.execute_script("arguments[0].click();", assistant_card)
    time.sleep(3)
    
    # 2. Click on chat text box (id: chat-message-input) and input "Hi"
    chat_input = driver.find_element(By.ID, "chat-message-input")
    chat_input.click()
    chat_input.send_keys("Hi")
    chat_input.send_keys(Keys.ENTER)
        
    print("Sent message. Waiting 4 seconds for chatbot response...")
    time.sleep(4)
    
    # 3. Verify the chatbot response is shown (last message must have 'justify-start' class)
    messages = driver.find_elements(By.XPATH, "//div[contains(@class, 'flex justify-start') or contains(@class, 'flex justify-end')]")
    assert len(messages) > 0, "No messages found in the chatbot screen!"
    
    last_message = messages[-1]
    last_message_class = last_message.get_attribute("class")
    print(f"Last message class: {last_message_class}")
    
    assert "justify-start" in last_message_class, f"Chatbot response is not the last message! Got: {last_message_class}"
    print("SUCCESS: Chatbot response is successfully displayed as the last message!")


# with ids
"""
- Click on rabbit button (no id)
- Click on chat text box (id: chat-message-input)
- Input text "Hi"
- Click keyboard enter key.
- Wait for 4 sec
- Wait for chatbot response
- If response visible mark as passed
"""



