import time
from tests.fh_test_helpers import (
    choose_endorsement_type,
    fill_endorsement_form,
    open_endorsement_request,
    open_first_policy_details,
    open_policy_tab,
)

def test_fh_endorsement_policy_corrections(driver, base_url):
    print("Starting Financial Health Endorsement structured policy corrections test...")

    # 1. Open first policy details
    print("Opening details of the first policy...")
    open_first_policy_details(driver, base_url)
    time.sleep(3)

    # 2. Click the "Endorsements" tab
    print("Selecting the 'Endorsements' tab...")
    open_policy_tab(driver, "Endorsements")

    # 3. Trigger the endorsement form
    print("Opening endorsement dropdown...")
    open_endorsement_request(driver)

    # 4. Select policy correction
    print("Selecting a field to correct...")
    choose_endorsement_type(driver, "Policy Corrections")

    # 5. Fill the new value
    print("Filling 'newValue' field...")
    fill_endorsement_form(driver, "Home Life Insurance")
    print("Submitted structured policy correction successfully!")

    print("SUCCESS: Endorsement policy correction test completed successfully!")
"""
financial health in home screen (ID is missing)
My policies button(Id is missing)
View Details (ID is missing)
Endorsements Button (ID is missing)
Request Changes (ID is missing)
Policy Corrections button(ID is missing)
input feild ids are missing 

"""