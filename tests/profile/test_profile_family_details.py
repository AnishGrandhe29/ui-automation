import pytest
import allure
from utils.config import Config
from pages.profile.profile_family_details_page import ProfileFamilyDetailsPage


@allure.feature("Profile")
@allure.story("Family Details")
@pytest.mark.usefixtures("driver_setup")
class TestProfileFamilyDetails:
    """
    Tests updating family and dependent details in the user profile.
    Uses the session-scoped shared driver.
    """

    @allure.title("Profile - Add Spouse and Dependent")
    def test_add_family_dependent(self):
        driver = self.driver
        family_page = ProfileFamilyDetailsPage(driver)

        with allure.step("Navigate to Profile Family tab"):
            family_page.navigate_to_family_tab(Config.BASE_URL)

        with allure.step("Fill Spouse Details"):
            family_page.set_spouse_details(
                name="Jane Doe",
                dob="1990-05-15"
            )

        with allure.step("Add and fill Dependent Details"):
            # Index 0 is for the first dependent
            family_page.add_dependent()
            family_page.set_dependent_details(
                index=0,
                name="Junior Doe",
                dob="2015-10-10",
                relationship="Child"
            )

        with allure.step("Save Family Details"):
            family_page.save()

        with allure.step("Verify session is still active after save"):
            assert "4healths" in driver.current_url, "Session lost after saving family details"
