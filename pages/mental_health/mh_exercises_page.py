from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time

class MHExercisesPage(BasePage):
    # Box Breathing
    BOX_BREATHING_CARD_BTN = (By.XPATH, "//h4[contains(text(), 'Box Breathing')]/parent::div/following-sibling::button | //div[@id='root']/div/div/div/main/section/div/div/div[2]/div[3]/div[2]/div/div/div[3]/div/button")
    START_BREATHING_BTN = (By.ID, "box-breathing-quick-calm-btn")
    BREATHING_CYCLE_TEXT = (By.XPATH, "//p[contains(text(), 'Cycle') or contains(., 'Cycle')]")
    CLOSE_BREATHING_BTN = (By.ID, "box-breathing-close-btn")
    KILL_BREATHING_BTN = (By.ID, "box-breathing-kill-anyway-btn")

    # Meditation
    MEDITATION_CARD_BTN = (By.XPATH, "//h4[contains(text(), 'Meditation')]/parent::div/following-sibling::button | //div[@id='root']/div/div/div/main/section/div/div/div[2]/div[3]/div/div[2]/div/div/button")
    MEDITATION_PLAY_PAUSE_BTN = (By.XPATH, "//button[contains(@class, 'bg-[#8b5cf6]')] | //div[@id='root']/div/div/div/main/section/div/div/div/div[5]/div[2]/button | //button[contains(., 'Start') or contains(., 'Play')]")
    MEDITATION_TIMER = (By.XPATH, "//*[contains(@class, 'text-6xl') and contains(@class, 'font-bold')]")
    CLOSE_MEDITATION_BTN = (By.XPATH, "//button[text()='X' or contains(@class, 'right-6') or contains(., 'X')]")
    KILL_MEDITATION_BTN = (By.XPATH, "//button[contains(text(), 'Kill') or contains(text(), 'kill') or contains(., 'Kill') or contains(@id, 'kill')]")

    def start_box_breathing(self):
        try:
            self.click(self.BOX_BREATHING_CARD_BTN)
        except Exception:
            self.js_click(self.wait_for_element(self.BOX_BREATHING_CARD_BTN))
        self.js_click(self.wait_for_element(self.START_BREATHING_BTN))
        
    def wait_for_breathing_cycle(self):
        time.sleep(4)
        return self.is_visible(self.BREATHING_CYCLE_TEXT)
        
    def stop_box_breathing(self):
        self.js_click(self.wait_for_element(self.CLOSE_BREATHING_BTN))
        self.click(self.KILL_BREATHING_BTN)

    def start_meditation(self):
        try:
            self.click(self.MEDITATION_CARD_BTN)
        except Exception:
            self.js_click(self.wait_for_element(self.MEDITATION_CARD_BTN))
            
        try:
            self.click(self.MEDITATION_PLAY_PAUSE_BTN)
        except Exception:
            self.js_click(self.wait_for_element(self.MEDITATION_PLAY_PAUSE_BTN))

    def pause_meditation_after(self, seconds: int):
        time.sleep(seconds)
        try:
            self.click(self.MEDITATION_PLAY_PAUSE_BTN)
        except Exception:
            pass

    def get_meditation_timer_text(self) -> str:
        el = self.wait_for_element(self.MEDITATION_TIMER)
        text = el.text or el.get_attribute("innerText")
        return text.strip()

    def stop_meditation(self):
        try:
            self.click(self.CLOSE_MEDITATION_BTN)
        except Exception:
            self.js_click(self.wait_for_element(self.CLOSE_MEDITATION_BTN))
            
        try:
            self.click(self.KILL_MEDITATION_BTN)
        except Exception:
            self.js_click(self.wait_for_element(self.KILL_MEDITATION_BTN))
