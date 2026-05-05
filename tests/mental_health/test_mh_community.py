import pytest
import allure
from utils.config import Config
from pages.mental_health.mh_community_page import MHCommunityPage


@allure.feature("Mental Health")
@allure.story("Community Leaderboard")
@pytest.mark.usefixtures("driver_setup")
class TestMHCommunity:
    """
    Tests the Mental Health Community flow, including handling the prologue carousel
    and verifying the leaderboard visibility.
    """

    @allure.title("MH - Complete Community Onboarding and Verify Leaderboard")
    def test_mh_community_flow(self):
        driver = self.driver
        community_page = MHCommunityPage(driver)

        with allure.step("Navigate to Mental Health Community"):
            community_page.navigate_to_community(Config.BASE_URL)

        with allure.step("Complete Onboarding Prologue (if visible)"):
            community_page.complete_prologue()

        with allure.step("Verify Community Page is visible"):
            assert community_page.is_on_community_page(), "Failed to reach Community dashboard"

        with allure.step("Verify Leaderboard visibility"):
            # Check if any planet or leaderboard rank is visible
            assert community_page.is_leaderboard_visible(), "Leaderboard/Planet UI not visible"

        with allure.step("Verify session is still active"):
            assert "4healths" in driver.current_url, "Lost session during MH Community test"
