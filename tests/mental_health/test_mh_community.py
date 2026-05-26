from pages.mental_health.mh_assessments_page import MHAssessmentsPage
from pages.mental_health.mh_community_page import MHCommunityPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_MH_community(driver, base_url):
    driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
    WebDriverWait(driver, 10).until(EC.url_contains("home"))
    
    mh_page = MHAssessmentsPage(driver)
    mh_page.navigate_to_mh_dashboard()
    
    community_page = MHCommunityPage(driver)
    community_page.navigate_to_community(base_url)
    
    expected_url = "https://apps-dev.callmeooo.com/callmeooo/mentalhealth/community"
    WebDriverWait(driver, 10).until(EC.url_to_be(expected_url))
    actual_url = driver.current_url
    print(f"Current URL after redirect: {actual_url}")
    assert actual_url == expected_url, f"Redirection failed. Expected: {expected_url}, Got: {actual_url}"

# with ids
"""
- Click on mental health card (no id)
- Open community tab on sidebar (id: sidebar-nav-community)
- Wait for 2 sec and check url
"""
