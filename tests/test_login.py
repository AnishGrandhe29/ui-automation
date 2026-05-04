import pytest
import allure
from pages.login_page import LoginPage
from utils.config import Config

@pytest.mark.usefixtures("driver_setup")
class TestLogin:
    
    @allure.feature("Authentication")
    @allure.story("Success Login")
    def test_valid_login(self, base_url):
        login_page = LoginPage(self.driver)
        
        with allure.step(f"Navigate to {base_url}"):
            self.driver.get(base_url)
        
        with allure.step("Perform login"):
            login_page.login(Config.TEST_USER, Config.TEST_PASSWORD)
            
        # Add an assertion to verify login success
        # Example: assert login_page.is_visible(DASHBOARD_LOCATOR)
        assert "4healths" in self.driver.current_url
