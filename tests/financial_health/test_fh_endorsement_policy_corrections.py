from pages.financial_health.fh_policies_page import FHPoliciesPage

def test_fh_endorsement_policy_corrections(driver, base_url):
    print("Starting Financial Health Endorsement structured policy corrections test...")
    
    policies_page = FHPoliciesPage(driver)

    print("Opening details of the first policy...")
    policies_page.open_first_policy_details(base_url)

    print("Selecting the 'Endorsements' tab...")
    policies_page.open_policy_tab("Endorsements")

    print("Opening endorsement dropdown...")
    policies_page.open_endorsement_request()

    print("Selecting a field to correct...")
    policies_page.choose_endorsement_type("Policy Corrections")

    print("Filling 'newValue' field...")
    policies_page.fill_endorsement_form("Home Life Insurance")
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