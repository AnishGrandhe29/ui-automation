from pages.chatbot.chatbot_page import ChatbotPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_chatbot_rename(driver, base_url):
    wait = WebDriverWait(driver, 20)

    if "chatbot" not in driver.current_url.lower():
        driver.get("https://apps-dev.callmeooo.com/callmeooo/chatbot")
        wait.until(EC.url_contains("chatbot"))
   
    chatbot_page = ChatbotPage(driver)
    chatbot_page.rename_active_session("rename test")
    
    print("Renamed session to 'rename test'.")

# with ids
"""
- Click on chat session (id: chat-session-1506948895438598144)
- Click on chat session options button (id: chat-session-options-btn-1506948895438598144)
- Click on chat rename button (id: chat-session-rename-btn-1506948895438598144)
- Click on chat rename button (id: chat-session-rename-input-btn-1506948895438598144)
- Type "rename test" and press keyboard enter key.
"""