from pages.mental_health.mh_assessments_page import MHAssessmentsPage
from pages.mental_health.mh_exercises_page import MHExercisesPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_MH_box_breathing(driver, base_url):
    driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
    WebDriverWait(driver, 10).until(EC.url_contains("home"))
    
    mh_page = MHAssessmentsPage(driver)
    mh_page.navigate_to_mh_dashboard()
    
    exercises_page = MHExercisesPage(driver)
    exercises_page.start_box_breathing()
    
    is_cycle_visible = exercises_page.wait_for_breathing_cycle()
    assert is_cycle_visible, "'Cycle' text is not visible!"
    print("SUCCESS: 'Cycle' text is visible!")
    
    exercises_page.stop_box_breathing()
    print("Box breathing test successfully completed and marked as passed!")

# with ids
"""
- Click on mental health card (no id)
- Click on start box breathing button (wrong id)
- Select mode for box breathing (id: box-breathing-quick-calm-btn)
- Click x button to close (id: box-breathing-close-btn)
- Click kill anyway button (id: box-breathing-kill-anyway-btn)
"""