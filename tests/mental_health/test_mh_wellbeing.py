from pages.mental_health.mh_assessments_page import MHAssessmentsPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_MH_wellbeing(driver, base_url):
    driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
    WebDriverWait(driver, 10).until(EC.url_contains("home"))
    
    mh_page = MHAssessmentsPage(driver)
    mh_page.navigate_to_mh_dashboard()
    
    mh_page.navigate_to_sidebar_assessments_tab()
    mh_page.start_wellbeing_assessment()
    
    q_ids = [
        "wellbeing-monitor-question-1455537647569694720-option-O5-btn",
        "wellbeing-monitor-question-1455537647573889024-option-O5-btn",
        "wellbeing-monitor-question-1455537647573889025-option-O5-btn",
        "wellbeing-monitor-question-1455537647573889026-option-O5-btn",
        "wellbeing-monitor-question-1455537647573889027-option-O5-btn"
    ]
    for q_id in q_ids:
        mh_page.answer_wellbeing_question(q_id)
        
    mh_page.close_wellbeing_assessment()

# with ids
"""
- Click on mental health card. (no id)
- Click on the assessments tab (id: sidebar-nav-assessments)
- Click on check wellbeing button (id: check-wellbeing-btn)
- Click on the role (id: wellbeing-monitor-role-1455514592968421376-btn)
- Q&A (wellbeing-monitor-question-1455537647569694720-option-O5-btn, wellbeing-monitor-question-1455537647573889024-option-O5-btn, wellbeing-monitor-question-1455537647573889025-option-O5-btn, wellbeing-monitor-question-1455537647573889026-option-O5-btn, wellbeing-monitor-question-1455537647573889027-option-O5-btn)
- Click close button (id: wellbeing-monitor-results-close-btn)
"""