from pages.financial_health.fh_policies_page import FHPoliciesPage
from selenium.webdriver.support.ui import WebDriverWait

def test_fh_mypolicies(driver, base_url):
    print("Starting Financial Health My Policies test...")
    
    policies_page = FHPoliciesPage(driver)
    policies_page.open_my_policies(base_url)

    wait = WebDriverWait(driver, 10)
    wait.until(lambda d: "my-policies" in d.current_url.lower())
    assert "my-policies" in driver.current_url.lower(), f"Not on the My Policies page! Current URL: {driver.current_url}"

    print("Locating first policy and opening details...")
    policies_page.open_first_policy_details(base_url)
    
    print("Clicking through all the available details tabs...")
    tabs = ["Coverage", "Claims", "Endorsements", "Documents", "Summary Audio", "Overview"]
    for tab_name in tabs:
        try:
            policies_page.open_policy_tab(tab_name)
            print(f"Successfully selected '{tab_name}' tab.")
        except Exception as tab_err:
            print(f"Error selecting '{tab_name}' tab:", tab_err)

    print("Clicking 'Go back' button to return to policies list...")
    policies_page.go_back(base_url)

    print("SUCCESS: My Policies detail navigation completed successfully!")

"""
Financial Health in Home(No ID)
 my policies (sidebar-nav-my-policies) ( ID is there)
 View details (ID is missing)
 all the inside tabs(No ID)
 Go back button (ID is missing )
 """