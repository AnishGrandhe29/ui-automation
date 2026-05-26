from pages.chatbot.chatbot_page import ChatbotPage
from selenium.webdriver.support.ui import WebDriverWait

def test_chatbot_new_chat(driver, base_url):
    print("Starting new chat test directly from the current chatbot screen...")
    WebDriverWait(driver, 10).until(lambda d: "chatbot" in d.current_url.lower())
    
    chatbot_page = ChatbotPage(driver)
    chatbot_page.start_new_chat()
    print("Clicked Start a New Chat button.")
    
    container_text = chatbot_page.get_new_chat_container_text()
    print(f"New chat container text: {container_text}")
    
    assert "Try asking" in container_text, f"'Try asking' words not visible in container! Got: {container_text}"
    print("SUCCESS: 'Try asking' is successfully displayed inside the expected container class!")

# with ids
"""
- click on new session button (id: chat-history-new-chat-btn)
"""