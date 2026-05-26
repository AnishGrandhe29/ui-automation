from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

class FHDashboardPage(BasePage):
    HEADER_TAB = (By.ID, "header-tab-financial-health")
    FH_CARD = (By.XPATH, "//h3[contains(text(), 'Financial Health')] | //p[contains(text(), 'Your Risk, Managed Right')] | //*[contains(text(), 'Financial Health')]")
    
    SIDEBAR_DASHBOARD = (By.ID, "sidebar-nav-dashboard")
    SIDEBAR_FREE_CONSULTATION = (By.ID, "sidebar-nav-free-consultation")
    SIDEBAR_MY_POLICIES = (By.ID, "sidebar-nav-my-policies")
    SIDEBAR_CLAIMS = (By.ID, "sidebar-nav-claims")
    SIDEBAR_CALCULATOR = (By.XPATH, "//a[contains(@id, 'calculator')] | //button[contains(@id, 'calculator')] | //*[contains(text(), 'Calculator') or contains(text(), 'Health Coverage')]")

    def enter_financial_health(self, base_url: str):
        if "financialhealth" in self.driver.current_url.lower():
            return
        try:
            btn = WebDriverWait(self.driver, 8).until(
                EC.any_of(
                    EC.element_to_be_clickable(self.HEADER_TAB),
                    EC.element_to_be_clickable(self.FH_CARD)
                )
            )
            self.js_click(btn)
            WebDriverWait(self.driver, 10).until(EC.url_contains("financialhealth"))
        except Exception:
            self.driver.get(f"{base_url}/financialhealth")
            WebDriverWait(self.driver, 10).until(EC.url_contains("financialhealth"))

    def navigate_sidebar(self, item_name: str):
        mapping = {
            "dashboard": self.SIDEBAR_DASHBOARD,
            "free-consultation": self.SIDEBAR_FREE_CONSULTATION,
            "my-policies": self.SIDEBAR_MY_POLICIES,
            "claims": self.SIDEBAR_CLAIMS,
            "calculator": self.SIDEBAR_CALCULATOR
        }
        
        locator = mapping.get(item_name)
        if not locator:
            # Fallback
            locator = (By.XPATH, f"//*[contains(text(), '{item_name.replace('-', ' ').title()}')]")
            
        try:
            link = self.wait_for_element(locator)
            self.js_click(link)
        except Exception:
            link = self.wait_for_element((By.XPATH, f"//*[contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), '{item_name.replace('-', ' ').lower()}')]"))
            self.js_click(link)
