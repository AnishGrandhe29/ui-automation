"""
Page Object for Mental Health > Community (Celestial Ascension leaderboard).

Based on: ooo-ui/src/components/MentalHealth/Community/CommunityPage.tsx
Route:    /mentalhealth/community
"""
import allure
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class MHCommunityPage(BasePage):
    # ── Navigation ──────────────────────────────────────────────────────────
    MH_ZONE_LINK = (By.XPATH, "//h3[text()='Mental Health']/ancestor::div[contains(@class,'cursor-pointer')]")
    COMMUNITY_TAB = (By.XPATH, "//div[contains(text(),'Community')]")

    # ── Onboarding ──────────────────────────────────────────────────────────
    PROLOGUE_SKIP_BTN = (By.XPATH, "//button[contains(.,'Skip') or contains(.,'Got it') or contains(.,'Get Started')]")
    
    # ── Leaderboard ─────────────────────────────────────────────────────────
    LEADERBOARD_CONTAINER = (By.XPATH, "//*[contains(text(),'Leaderboard') or contains(@class,'Leaderboard')]")
    PLANET_SVG = (By.XPATH, "//*[local-name()='svg' and contains(@class,'planet')]")

    @allure.step("Navigate to MH Community")
    def navigate_to_community(self, base_url: str):
        # We assume we are already on home page and MH card has been clicked
        # or we just click the sidebar link directly if we are in MH Dashboard
        try:
            community_link = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.ID, "sidebar-nav-community")))
            self.driver.execute_script("arguments[0].click();", community_link)
        except:
            # Fallback
            self.driver.get(base_url.rstrip("/") + "/mentalhealth/community")

    @allure.step("Complete/Skip onboarding prologue")
    def complete_prologue(self):
        try:
            skip = WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable(self.PROLOGUE_SKIP_BTN))
            self.driver.execute_script("arguments[0].click();", skip)
        except:
            pass # Already gone or not visible

    @allure.step("Verify if leaderboard is visible")
    def is_leaderboard_visible(self) -> bool:
        try:
            WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(self.LEADERBOARD_CONTAINER))
            return True
        except:
            # Check for planets if text isn't found
            try:
                WebDriverWait(self.driver, 5).until(EC.presence_of_element_located(self.PLANET_SVG))
                return True
            except:
                return False

    def is_on_community_page(self) -> bool:
        return "community" in self.driver.current_url.lower()
