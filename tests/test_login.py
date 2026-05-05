import pytest
import allure
from pages.login_page import LoginPage
from utils.config import Config


@pytest.mark.usefixtures("fresh_driver_setup")
class TestLogin:
    """
    Uses a fresh (unauthenticated) browser so the landing page
    with the Login button is visible.
    """

    @allure.feature("Authentication")
    @allure.story("Success Login")
    def test_valid_login(self, base_url):
        login_page = LoginPage(self.driver)

        with allure.step(f"Navigate to {base_url}"):
            self.driver.get(base_url)

        with allure.step("Perform login"):
            login_page.login(Config.TEST_USER, Config.TEST_PASSWORD)

        with allure.step("Verify landing on 4Healths dashboard"):
            assert "4healths" in self.driver.current_url
