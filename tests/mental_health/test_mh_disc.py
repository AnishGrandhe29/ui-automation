from pages.mental_health.mh_assessments_page import MHAssessmentsPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_MH_Disc_test(driver, base_url):
    driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
    WebDriverWait(driver, 10).until(EC.url_contains("home"))
    
    mh_page = MHAssessmentsPage(driver)
    mh_page.navigate_to_mh_dashboard()
    mh_page.start_disc_assessment()
    
    # Q&A 
    for i in range(1, 11):
        mh_page.answer_disc_question(i)
        
    mh_page.close_disc_assessment()

# test with ids
"""
- open mental health card (no id)
- click retake Disc (no id)
- click start assessment (no id)
- Click answers with id: btn-disc-q1-I, btn-disc-q2-I, btn-disc-q3-I ... btn-disc-q10-I
- Click close button (id: btn-close-onboarding-modal)
"""