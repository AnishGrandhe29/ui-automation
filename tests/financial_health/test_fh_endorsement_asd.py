from pages.financial_health.fh_policies_page import FHPoliciesPage

def test_fh_endorsement_asd(driver, base_url):
    print("Starting Financial Health Endorsement manual correction test...")
    
    policies_page = FHPoliciesPage(driver)

    print("Opening details of the first policy...")
    policies_page.open_first_policy_details(base_url)

    print("Selecting the 'Endorsements' tab...")
    policies_page.open_policy_tab("Endorsements")

    print("Opening correction request form...")
    policies_page.open_endorsement_request()

    print("Selecting asset/manual correction option...")
    policies_page.choose_endorsement_type("Asset Details Correction")

    print("Filling manual correction form fields...")
    policies_page.fill_endorsement_form("Change: Max Verstappen")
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