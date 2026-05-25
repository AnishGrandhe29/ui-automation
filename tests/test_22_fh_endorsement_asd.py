import time
from tests.fh_test_helpers import (
    choose_endorsement_type,
    fill_endorsement_form,
    open_endorsement_request,
    open_first_policy_details,
    open_policy_tab,
)

def test_fh_endorsement_asd(driver, base_url):
    print("Starting Financial Health Endorsement manual correction test...")

    # 1. Open first policy details
    print("Opening details of the first policy...")
    open_first_policy_details(driver, base_url)
    time.sleep(3)

    # 2. Click the "Endorsements" tab
    print("Selecting the 'Endorsements' tab...")
    open_policy_tab(driver, "Endorsements")

    # 3. Click the Request Correction button
    print("Opening correction request form...")
    open_endorsement_request(driver)

    # 4. Select Asset/manual correction path
    print("Selecting asset/manual correction option...")
    choose_endorsement_type(driver, "Asset Details Correction")

    # 5. Fill out whichever form the current UI renders
    print("Filling manual correction form fields...")
    fill_endorsement_form(driver, "Change: Max Verstappen")
    print("Submitted manual correction request successfully!")

    print("SUCCESS: Endorsement manual correction test completed successfully!")
"""
financial health in home screen (ID is missing)
My policies button(Id is missing)
View Details (ID is missing)
Endorsements Button (ID is missing)
Request Changes (ID is missing)
Asset Details Correction button(ID is missing)
Submit Button (ID is missing)
"""