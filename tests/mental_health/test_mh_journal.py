from pages.mental_health.mh_assessments_page import MHAssessmentsPage
from pages.mental_health.mh_journal_page import MHJournalPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_MH_journal(driver, base_url):
    driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
    WebDriverWait(driver, 10).until(EC.url_contains("home"))
    
    mh_page = MHAssessmentsPage(driver)
    mh_page.navigate_to_mh_dashboard()
    
    journal_page = MHJournalPage(driver)
    journal_page.start_journal_writing()
    
    lorem_ipsum = (
        "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, "
        "dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula "
        "massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est "
        "eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, "
        "consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras "
        "vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque "
        "sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices "
        "posuere cubilia curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas "
        "adipiscing ante non diam sodales hendrerit. Ut velit mauris, egestas sed, gravida nec, ornare ut, mi. "
        "Aenean ut orci vel massa suscipit pulvinar. Nulla sollicitudin. Integer facilisis ligula non orci "
        "interdum, sed varius libero feugiat. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. "
        "Pellentesque congue."
    )
    journal_page.write_entry(lorem_ipsum)
    journal_page.save_entry()
    
    journal_page.handle_streak_popup_or_verify_toast()

# with ids
"""
- Open mental health card (no id)
- Click start journal writing (no id)
- Click correct mode button (id: gratitude-journal-take-my-time-btn)
- Click on text area (id: gratitude-journal-entry-input)
- Type text (Lorem ipsum 200 words)
- Click save entry button (no id)
- Click continue if streak popup appears (no id)
"""