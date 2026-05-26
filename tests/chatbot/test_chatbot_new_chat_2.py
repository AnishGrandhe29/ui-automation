from pages.chatbot.chatbot_page import ChatbotPage
from selenium.webdriver.support.ui import WebDriverWait

def test_chatbot_new_chat(driver, base_url):
    wait = WebDriverWait(driver, 20)

    print("Starting new chat test directly from the current chatbot screen...")
    if "chatbot" not in driver.current_url.lower():
        driver.get("https://apps-dev.callmeooo.com/callmeooo/chatbot")
        wait.until(lambda d: "chatbot" in d.current_url.lower())
    
    chatbot_page = ChatbotPage(driver)
    chatbot_page.start_new_chat()
    print("Clicked Start a New Chat button.")
    
    container_text = chatbot_page.get_new_chat_container_text()
    print(f"New chat container text: {container_text}")
    
    assert "Try asking" in container_text, f"'Try asking' words not visible in container! Got: {container_text}"
    print("SUCCESS: 'Try asking' is successfully displayed inside the expected container class!")
