from pages.chatbot.chatbot_page import ChatbotPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_chatbot_response(driver, base_url):
    driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
    WebDriverWait(driver, 10).until(EC.url_contains("home"))
    
    chatbot_page = ChatbotPage(driver)
    chatbot_page.navigate_to_chatbot()
    
    chatbot_page.send_message("Hi")
    print("Sent message. Waiting for chatbot response...")
    
    last_message_class = chatbot_page.wait_for_chatbot_response()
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
