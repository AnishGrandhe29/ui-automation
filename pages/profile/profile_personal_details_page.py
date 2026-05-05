"""
Page Object for Profile > Personal Details form.

Based on: ooo-ui/src/components/Profile/ProfileAnalysisForm.tsx
Route:    /profile  (step "personal" is the first step shown by default)

Fields:
  - dob           → <input type="date" name="dob">
  - gender        → DropdownSelect (custom React dropdown — use text matching)
  - maritalStatus → DropdownSelect (custom React dropdown — use text matching)
  - Save button   → <button type="submit">Save</button>
"""
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class ProfilePersonalDetailsPage(BasePage):
    # ── Navigation ──────────────────────────────────────────────────────────
    # Profile is reached via direct URL — /profile
    # The profile avatar/user button in the nav header opens the profile page.
    # Multiple selectors tried in priority order (see _open_profile_via_avatar).
    AVATAR_SELECTORS = [
        (By.XPATH, "//div[@aria-label='Go to profile page']"),
        (By.XPATH, "//a[@href='/profile' or contains(@href,'profile')]"),
        (By.XPATH, "//button[@aria-label='profile' or @aria-label='user' or @aria-label='account']"),
        (By.XPATH, "//nav//button[.//circle]"),           # SVG circle inside nav button
        (By.XPATH, "//header//button[.//circle]"),        # SVG circle inside header button
        (By.XPATH, "(//button[.//svg])[last()]"),         # last SVG-button (usually user menu)
    ]

    # ── Personal Details form fields ────────────────────────────────────────
    # Source: ProfileAnalysisForm.tsx — case "personal" block
    DOB_INPUT = (By.NAME, "dob")

    # Gender & MaritalStatus are rendered by the custom <DropdownSelect> component.
    # We target the trigger button based on the label above it.
    GENDER_TRIGGER     = (By.XPATH, "//label[normalize-space()='Gender']/following-sibling::button")
    MARITAL_TRIGGER    = (By.XPATH, "//label[normalize-space()='Marital Status']/following-sibling::button")

    # Save/submit button — TSX uses 'Save' text inside the button
    SAVE_BUTTON        = (By.XPATH, "//button[normalize-space()='Save']")

    # ── Locators for step-tab navigation (sidebar buttons) ─────────────────
    PERSONAL_TAB = (By.XPATH, "//button[normalize-space()='Personal Details' or .//span[normalize-space()='Personal Details']]")
    FAMILY_TAB   = (By.XPATH, "//button[normalize-space()='Family Details'   or .//span[normalize-space()='Family Details']]")

    def navigate_to_profile(self, base_url: str):
        """Navigate directly to /profile page."""
        profile_url = base_url.rstrip("/").rsplit("/4healths", 1)[0] + "/callmeooo/4healths"
        # Use the SPA hash/path — profile is at /profile within the React app
        self.driver.get(base_url)
        # Click avatar to open profile
        self._open_profile_via_avatar()

    def _open_profile_via_avatar(self):
        """Try multiple locator strategies to click the profile avatar."""
        import time
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline:
            for locator in self.AVATAR_SELECTORS:
                try:
                    el = self.driver.find_element(*locator)
                    self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", el)
                    self.driver.execute_script("arguments[0].click();", el)
                    # Wait a moment for navigation
                    time.sleep(1)
                    return
                except Exception:
                    pass
            time.sleep(0.5)
        raise TimeoutError("Could not find/click profile avatar within 15 seconds")

    def click_personal_tab(self):
        """Click the Personal Details step tab."""
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.PERSONAL_TAB)
        ).click()

    @allure.step("Set Date of Birth to {dob}")
    def set_dob(self, dob: str):
        """
        Fill the date-of-birth input.
        dob format: YYYY-MM-DD (e.g. '2004-04-07')
        """
        el = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.DOB_INPUT)
        )
        el.clear()
        el.send_keys(dob)

    @allure.step("Select Gender: {gender}")
    def select_gender(self, gender: str):
        """Open the Gender dropdown and pick the option matching gender string."""
        self._select_dropdown(self.GENDER_TRIGGER, gender)

    @allure.step("Select Marital Status: {marital_status}")
    def select_marital_status(self, marital_status: str):
        """Open the Marital Status dropdown and pick the matching option."""
        self._select_dropdown(self.MARITAL_TRIGGER, marital_status)

    def _select_dropdown(self, trigger_locator, option_text: str):
        """Override or use the base method with specialized waiting if needed."""
        # The base method in BasePage is now robust enough for Radix.
        super()._select_dropdown(trigger_locator, option_text)

    @allure.step("Submit Personal Details form")
    def save(self):
        """Click the Save button to submit the personal details form."""
        btn = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.SAVE_BUTTON)
        )
        self.driver.execute_script("arguments[0].click();", btn)

    def is_on_profile_page(self) -> bool:
        """Check we landed on the /profile route."""
        return "profile" in self.driver.current_url.lower()
