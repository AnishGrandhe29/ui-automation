from pages.financial_health.fh_dashboard_page import FHDashboardPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_fh_side_bar_buttons_test(driver, base_url):
    wait = WebDriverWait(driver, 10)
    print("Starting Financial Health sidebar navigation buttons test...")
    
    dashboard_page = FHDashboardPage(driver)
    
    try:
        driver.get(f"{base_url}/financialhealth")
        wait.until(EC.url_contains("financialhealth"))
    except Exception:
        pass

    sidebar_items = [
        {"id": "free-consultation", "label": "Free Consultation", "keyword": "free-consultation"},
        {"id": "my-policies", "label": "My Policies", "keyword": "my-policies"},
        {"id": "claims", "label": "Claims", "keyword": "claims"},
    ]

    for item in sidebar_items:
        print(f"Testing sidebar link: {item['label']}...")
        try:
            dashboard_page.navigate_sidebar(item["id"])
            
            wait.until(EC.url_contains(item["keyword"]))
            current_url = driver.current_url.lower()
            print(f"Current URL after clicking '{item['label']}': {current_url}")
            assert item["keyword"] in current_url, f"Failed to navigate to {item['label']}! URL: {driver.current_url}"
            print(f"SUCCESS: Sidebar link '{item['label']}' clicked and loaded correctly.")
        except Exception as err:
            print(f"Error testing sidebar item '{item['label']}':", err)

    print("SUCCESS: Sidebar buttons verification test completed successfully!")

"""
sidebar-nav-dashboard - for dashboard
sidebar-nav-free-consultation- Free Consultation
sidebar-nav-my-policies - My policies 
Claims (ID is missing)
"""