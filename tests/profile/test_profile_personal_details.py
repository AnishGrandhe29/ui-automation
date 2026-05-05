import pytest
import allure
from utils.config import Config
from pages.profile.profile_personal_details_page import ProfilePersonalDetailsPage


@allure.feature("Profile")
@allure.story("Personal Details")
@pytest.mark.usefixtures("driver_setup")
class TestProfilePersonalDetails:
    """
    Tests updating personal details (DOB, gender) in the user profile.
    Uses the session-scoped shared (already logged-in) driver.
    """

    @allure.title("Profile - Update Personal Details (DOB, Gender)")
    def test_update_personal_details(self):
        driver = self.driver
        profile_page = ProfilePersonalDetailsPage(driver)

        with allure.step("Navigate to Profile page"):
            profile_page.navigate_to_profile(Config.BASE_URL)
            assert profile_page.is_on_profile_page(), "Failed to land on Profile page"

        with allure.step("Fill in Personal Details"):
            profile_page.set_dob("2004-04-07")
            profile_page.select_gender("Male")
            profile_page.select_marital_status("Single")

        with allure.step("Submit personal details form"):
            profile_page.save()

        with allure.step("Verify session stability after save"):
            # If the save was successful, we should still be on the profile page or redirected to dashboard
            # and the URL should still contain the app context.
            assert "4healths" in driver.current_url, "Session lost after saving personal details"
