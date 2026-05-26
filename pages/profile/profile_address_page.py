from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage

class ProfileAddressPage(BasePage):
    TAB = (By.XPATH, "//*[@id='step-button-trovity-address'] | //*[contains(text(), 'Address') or contains(text(), 'address')]")
    STATE_BTN = (By.XPATH, "//*[@id='radix-:rd:' or @id='radix-:r20:'] | //label[contains(text(), 'State') or contains(., 'State')]/..//button")
    CITY_BTN = (By.XPATH, "//*[@id='radix-:r9:' or @id='radix-:r22:'] | //label[contains(text(), 'City') or contains(., 'City')]/..//button")
    OPTION = (By.XPATH, "//*[@role='menuitem' or @role='option' or contains(@class, 'cursor-pointer')]")
    ADDRESS_FIELD = (By.XPATH, "//textarea[@name='address'] | //textarea[contains(@class, 'resize-none') and @placeholder='Enter your address']")
    SAVE_BTN = (By.XPATH, "//form//button[contains(@class, 'inline-flex') and contains(@class, 'rounded-lg') and @type='button'] | //button[contains(@class, 'whitespace-now') and contains(@class, 'rounded-lg')]")
    TOAST = (By.XPATH, "//*[contains(text(), 'saved successfully') or contains(text(), 'Profile data saved') or contains(text(), 'saved')]")

    def go_to_address_tab(self):
        self.js_click(self.wait_for_element(self.TAB))

    def select_state(self):
        self.js_click(self.wait_for_element(self.STATE_BTN))
        self.js_click(self.wait_for_element(self.OPTION))

    def select_city(self):
        self.js_click(self.wait_for_element(self.CITY_BTN))
        self.js_click(self.wait_for_element(self.OPTION))

    def set_address(self, address: str):
        el = self.wait_for_element(self.ADDRESS_FIELD)
        self.js_click(el)
        el.send_keys(Keys.CONTROL + "a")
        el.send_keys(Keys.BACKSPACE)
        el.send_keys(address)

    def save(self):
        self.js_click(self.wait_for_element(self.SAVE_BTN))

    def verify_success_toast(self):
        toast = self.wait_for_element(self.TOAST)
        return toast.is_displayed()
