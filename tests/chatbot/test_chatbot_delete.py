from pages.chatbot.chatbot_page import ChatbotPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_chatbot_delete(driver, base_url):
    wait = WebDriverWait(driver, 20)

    print("Starting chatbot delete test from the current state...")
    if "chatbot" not in driver.current_url.lower():
        driver.get("https://apps-dev.callmeooo.com/callmeooo/chatbot")
        wait.until(EC.url_contains("chatbot"))
    
    chatbot_page = ChatbotPage(driver)
    chatbot_page.delete_active_session()
    
    print("SUCCESS: Session deleted successfully!")

# with ids
"""
- Click on chat session (id: chat-session-1506948895438598144)
- Click on chat session options button (id: chat-session-options-btn-1506948895438598144)
- click delete session button (id: chat-session-delete-btn-1506948895438598144)
"""