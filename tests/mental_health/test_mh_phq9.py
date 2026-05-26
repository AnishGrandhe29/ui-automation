from pages.mental_health.mh_assessments_page import MHAssessmentsPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_MH_PHQ9(driver, base_url):
    driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
    WebDriverWait(driver, 10).until(EC.url_contains("home"))
    
    mh_page = MHAssessmentsPage(driver)
    mh_page.navigate_to_mh_dashboard()
    mh_page.navigate_to_assessments_tab()
    mh_page.start_phq9_assessment()
    
    for _ in range(9):
        mh_page.answer_generic_assessment_question()
        
    mh_page.close_generic_assessment()

# new ids
"""
- Click on mental health card (no id)
- Click on assessments tab (no id)
- Click start phq9 (id: start-phq9-btn)
- Click answers option for each question (no ids)
- Click x button to close (no id)
"""