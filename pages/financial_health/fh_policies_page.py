from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.financial_health.fh_dashboard_page import FHDashboardPage

class FHPoliciesPage(FHDashboardPage):
    VIEW_DETAILS_BTN = (By.ID, "policy-view-details-0")
    GO_BACK_BTN = (By.XPATH, "//button[@aria-label='Go back'] | //button[@title='Back'] | //button[contains(@class, 'arrow-left')]")
    
    # Endorsement locators
    REQUEST_CHANGES_BTN = (By.XPATH, "//button[contains(translate(normalize-space(.), 'abcdefghijklmnopqrstuvwxyz', 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'), 'REQUEST CHANGES')] | //*[self::button or @role='button'][contains(translate(normalize-space(.), 'abcdefghijklmnopqrstuvwxyz', 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'), 'REQUEST CHANGES')]")
    SUBMIT_BTN = (By.XPATH, "//div[@role='dialog']//button[contains(., 'Submit')] | //button[@type='submit' or contains(., 'Submit') or contains(., 'Request')]")

    def open_my_policies(self, base_url: str):
        self.enter_financial_health(base_url)
        try:
            self.navigate_sidebar("my-policies")
            WebDriverWait(self.driver, 10).until(EC.url_contains("my-policies"))
        except Exception:
            self.driver.get(f"{base_url}/financialhealth/my-policies")
            WebDriverWait(self.driver, 10).until(EC.url_contains("my-policies"))

    def open_first_policy_details(self, base_url: str):
        self.open_my_policies(base_url)
        try:
            btn = self.wait_for_element(self.VIEW_DETAILS_BTN)
            self.js_click(btn)
        except Exception:
            btn = self.wait_for_element((By.XPATH, "(//button[contains(., 'View Details') or contains(., 'Details')])[1]"))
            self.js_click(btn)

    def open_policy_tab(self, tab_name: str):
        locator = (By.XPATH, f"//button[.//span[normalize-space()='{tab_name}'] or normalize-space()='{tab_name}'] | //*[normalize-space()='{tab_name}']")
        btn = self.wait_for_element(locator)
        self.js_click(btn)

    def go_back(self, base_url: str):
        try:
            self.js_click(self.wait_for_element(self.GO_BACK_BTN))
            WebDriverWait(self.driver, 10).until(EC.url_contains("my-policies"))
        except Exception:
            self.driver.get(f"{base_url}/financialhealth/my-policies")

    def open_endorsement_request(self):
        btn = self.wait_for_element(self.REQUEST_CHANGES_BTN)
        self.js_click(btn)
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//div[contains(., 'Raise a Request') or contains(., 'Policy Corrections') or contains(., 'Asset Details')]"))
        )

    def choose_endorsement_type(self, type_name: str):
        dialog_scope = "//div[@role='dialog']"
        locator = (By.XPATH, f"{dialog_scope}//*[contains(normalize-space(.), '{type_name}') and (self::button or @role='button' or contains(@class, 'cursor-pointer') or contains(@class, 'rounded') or contains(@class, 'border'))]")
        try:
            btn = self.wait_for_element(locator)
            self.js_click(btn)
        except Exception:
            fallback = (By.XPATH, f"({dialog_scope}//*[self::button or @role='button' or contains(@class, 'cursor-pointer') or contains(@class, 'hover:bg-') or contains(@class, 'border')][not(contains(., 'Go Back')) and not(contains(., 'Submit')) and not(contains(@class, 'right-3'))])[1]")
            btn = self.wait_for_element(fallback)
            self.js_click(btn)

        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//div[@role='dialog']//input[@name='newValue'] | //div[@role='dialog']//*[contains(., 'New Value')] | //div[@role='dialog']//input[@name='existingError'] | //div[@role='dialog']//textarea"))
        )

    def fill_endorsement_form(self, new_value: str):
        try:
            dropdown = self.wait_for_element((By.XPATH, "//label[contains(., 'Policy Details')]/following::button[contains(., 'Select an option')][1] | //button[contains(., 'Select an option')]"))
            self.js_click(dropdown)
            option = self.wait_for_element((By.XPATH, "//*[(@role='option' or @role='menuitem') and normalize-space()] | //div[@data-radix-popper-content-wrapper]//*[normalize-space() and not(self::svg) and not(self::path)]"))
            self.js_click(option)
        except Exception:
            pass
            
        try:
            new_val_input = self.wait_for_element((By.XPATH, "//input[@name='newValue'] | //label[contains(., 'New Value')]/following::input[not(@disabled)][1] | //div[@role='dialog']//input[not(@disabled) and not(contains(@class, 'opacity-0'))][last()]"))
            new_val_input.clear()
            new_val_input.send_keys(new_value)
        except Exception:
            err_input = self.wait_for_element((By.XPATH, "//input[@name='existingError'] | //label[contains(., 'Existing') or contains(., 'Error')]/following::textarea[1] | //label[contains(., 'Existing') or contains(., 'Error')]/following::input[1]"))
            err_input.clear()
            err_input.send_keys("Name is not correct")
            
            mod_req = self.wait_for_element((By.XPATH, "//input[@name='modificationRequired'] | //label[contains(., 'Modification') or contains(., 'Required')]/following::textarea[1] | //label[contains(., 'Modification') or contains(., 'Required')]/following::input[1]"))
            mod_req.clear()
            mod_req.send_keys(new_value)
            
        submit_btn = self.wait_for_element(self.SUBMIT_BTN)
        self.js_click(submit_btn)
