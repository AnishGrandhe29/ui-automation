from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage

class ChatbotPage(BasePage):
    # Locators
    ASSISTANT_CARD = (By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/section/div[2]/div/button | //*[contains(text(), 'Chat with') or contains(text(), 'Assistant')]")
    CHAT_INPUT = (By.ID, "chat-message-input")
    NEW_CHAT_BTN = (By.XPATH, "//*[@id='chat-history-new-chat-btn' or @id='chat-new-chat-btn'] | //button[contains(text(), 'Start a New Chat') or contains(., 'Start a New Chat')]")
    
    # Message bubbles
    MESSAGE_BUBBLES = (By.XPATH, "//div[contains(@class, 'flex justify-start') or contains(@class, 'flex justify-end')]")
    
    # Session management
    ACTIVE_SESSION = (By.CSS_SELECTOR, "button[id^='chat-session-'][aria-current='true']")
    FALLBACK_SESSION_NEW = (By.XPATH, "//button[@title='New Chat' or contains(., 'New Chat')]")
    FALLBACK_SESSION_ANY = (By.CSS_SELECTOR, "button[id^='chat-session-']:not([id^='chat-session-options-btn-'])")

    def navigate_to_chatbot(self):
        try:
            self.click(self.ASSISTANT_CARD)
        except Exception:
            self.js_click(self.wait_for_element(self.ASSISTANT_CARD))

    def send_message(self, message: str):
        el = self.wait_for_element(self.CHAT_INPUT)
        el.click()
        el.send_keys(message)
        el.send_keys(Keys.ENTER)

    def wait_for_chatbot_response(self) -> str:
        # Wait until there are at least two messages (user + bot)
        from selenium.webdriver.support.ui import WebDriverWait
        WebDriverWait(self.driver, 15).until(lambda d: len(d.find_elements(*self.MESSAGE_BUBBLES)) >= 2)
        messages = self.driver.find_elements(*self.MESSAGE_BUBBLES)
        last_message = messages[-1]
        return last_message.get_attribute("class")
        
    def start_new_chat(self):
        try:
            self.click(self.NEW_CHAT_BTN)
        except Exception:
            self.js_click(self.wait_for_element(self.NEW_CHAT_BTN))

    def get_new_chat_container_text(self) -> str:
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        try:
            container = WebDriverWait(self.driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, "div.md\\:flex.hidden.flex-wrap.gap-3.justify-start.items-center.px-4.mt-1")))
        except Exception:
            container = WebDriverWait(self.driver, 10).until(EC.presence_of_element_located((By.XPATH, "//*[contains(@class, 'flex-wrap') and contains(@class, 'justify-start') and contains(., 'Try asking')]")))
        return container.text or container.get_attribute("innerText")

    def _get_active_session(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        wait = WebDriverWait(self.driver, 10)
        try:
            return wait.until(EC.presence_of_element_located(self.ACTIVE_SESSION))
        except Exception:
            try:
                return wait.until(EC.presence_of_element_located(self.FALLBACK_SESSION_NEW))
            except Exception:
                return wait.until(EC.presence_of_element_located(self.FALLBACK_SESSION_ANY))

    def rename_active_session(self, new_name: str):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        wait = WebDriverWait(self.driver, 10)
        
        session = self._get_active_session()
        self.js_click(session)
        
        parent_div = session.find_element(By.XPATH, "..")
        
        try:
            options_btn = wait.until(lambda _: parent_div.find_element(By.CSS_SELECTOR, "[id^='chat-session-options-btn-']"))
        except Exception:
            options_btn = wait.until(lambda _: parent_div.find_element(By.XPATH, ".//button[@aria-label='Session options' or contains(@id, 'radix-') or contains(@id, 'options-btn')]"))
            
        self.js_click(options_btn)
        
        try:
            rename_option = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "[id^='chat-session-rename-']")))
            self.js_click(rename_option)
        except Exception:
            rename_option = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[contains(text(), 'Rename')]")))
            rename_option.click()
            
        input_field = wait.until(lambda _: parent_div.find_element(By.CSS_SELECTOR, "input[id^='chat-session-title-input-']"))
        input_field.click()
        for _ in range(50):
            input_field.send_keys(Keys.BACKSPACE)
            
        input_field.send_keys(new_name)
        input_field.send_keys(Keys.ENTER)
        wait.until(EC.invisibility_of_element(input_field))

    def delete_active_session(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        wait = WebDriverWait(self.driver, 10)
        
        session = self._get_active_session()
        self.js_click(session)
        
        parent_div = session.find_element(By.XPATH, "..")
        
        try:
            options_btn = wait.until(lambda _: parent_div.find_element(By.CSS_SELECTOR, "[id^='chat-session-options-btn-']"))
        except Exception:
            options_btn = wait.until(lambda _: parent_div.find_element(By.XPATH, ".//button[@aria-label='Session options' or contains(@id, 'radix-') or contains(@id, 'options-btn')]"))
            
        self.js_click(options_btn)
        
        try:
            delete_option = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "[id^='chat-session-delete-']")))
            self.js_click(delete_option)
        except Exception:
            delete_option = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[contains(text(), 'Delete')]")))
            delete_option.click()
            
        wait.until(EC.staleness_of(session))
