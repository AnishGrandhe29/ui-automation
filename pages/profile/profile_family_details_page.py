"""
Page Object for Profile > Family Details form.

Based on: ooo-ui/src/components/Profile/ProfileAnalysisForm.tsx
Route:    /profile  (step "family" — second tab in the sidebar)
"""
import allure
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class ProfileFamilyDetailsPage(BasePage):
    # ── Step tab (sidebar) ──────────────────────────────────────────────────
    FAMILY_TAB = (
        By.XPATH,
        "//button[normalize-space()='Family Details' or .//span[normalize-space()='Family Details']]"
    )

    # ── Dependent row inputs (indexed) ─────────────────────────────────────
    def _dep_name(self, idx: int):
        return (By.NAME, f"dependents[{idx}].name")

    def _dep_relation(self, idx: int):
        return (By.NAME, f"dependents[{idx}].relation")

    def _dep_dob(self, idx: int):
        return (By.NAME, f"dependents[{idx}].dob")

    # ── Spouse fields ────────────────────────────────────────────────────────
    SPOUSE_NAME = (By.NAME, "spouseName")
    SPOUSE_DOB  = (By.NAME, "spouseDob")

    # ── Add Dependent button ─────────────────────────────────────────────────
    ADD_DEPENDENT_BTN = (
        By.XPATH,
        "//button[.//span[normalize-space()='Add'] or normalize-space()='Add']"
    )

    # ── Save / submit ────────────────────────────────────────────────────────
    SAVE_BUTTON = (By.XPATH, "//button[normalize-space()='Save']")

    @allure.step("Navigate to Family Tab")
    def navigate_to_family_tab(self, base_url: str):
        self.driver.get(base_url)
        # Assuming profile can be reached via /profile
        self.driver.get(base_url.rstrip("/") + "/profile")
        try:
            WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.FAMILY_TAB)).click()
        except:
            # Try to find avatar first if direct navigation fails
            from pages.profile.profile_personal_details_page import ProfilePersonalDetailsPage
            ProfilePersonalDetailsPage(self.driver)._open_profile_via_avatar()
            WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.FAMILY_TAB)).click()

    @allure.step("Fill Spouse Details: {name}, {dob}")
    def set_spouse_details(self, name: str, dob: str):
        self._fill_input(self.SPOUSE_NAME, name)
        self._fill_input(self.SPOUSE_DOB, dob)

    @allure.step("Add new dependent")
    def add_dependent(self):
        btn = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.ADD_DEPENDENT_BTN))
        self.driver.execute_script("arguments[0].click();", btn)
        time.sleep(1) # Wait for row to appear

    @allure.step("Set Dependent {index} details: {name}, {dob}, {relationship}")
    def set_dependent_details(self, index: int, name: str, dob: str, relationship: str):
        self._fill_input(self._dep_name(index), name)
        self._fill_input(self._dep_dob(index), dob)
        self._fill_input(self._dep_relation(index), relationship)

    def _fill_input(self, locator, value: str):
        el = WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", el)
        el.clear()
        el.send_keys(value)

    def _select_dropdown(self, trigger_locator, option_text: str):
        super()._select_dropdown(trigger_locator, option_text)

    @allure.step("Submit Family Details form")
    def save(self):
        btn = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.SAVE_BUTTON))
        self.driver.execute_script("arguments[0].click();", btn)

    def is_on_profile_page(self) -> bool:
        return "profile" in self.driver.current_url.lower()
