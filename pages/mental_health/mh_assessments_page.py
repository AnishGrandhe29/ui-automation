from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class MHAssessmentsPage(BasePage):
    # Locators
    MH_CARD = (By.XPATH, "//*[contains(text(), 'Mental Health')] | //div[@id='root']/div/div/div/main/section/div/div/div/div/div/div[4]/div[2]/div/div[2]")
    ASSESSMENTS_TAB = (By.LINK_TEXT, "Assessments")
    
    # Disc
    RETAKE_DISC_BTN = (By.XPATH, "//*[contains(text(), 'Retake DISC')] | //div[@id='root']/div/div/div/main/section/div/div/div[2]/div[3]/div[2]/div/div/div/button/span")
    START_DISC_BTN = (By.XPATH, "//*[contains(text(), 'Start Assessment')] | //div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div[2]/div/div/div/button")
    CLOSE_DISC_BTN = (By.ID, "btn-close-onboarding-modal")
    
    # GAD7 & PHQ9
    START_GAD7_BTN = (By.ID, "start-gad7-btn")
    START_PHQ9_BTN = (By.ID, "start-phq9-btn")
    GENERIC_ANSWER_BTN = (By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div/div[2]/div/div/div[2]/button")
    GENERIC_CLOSE_BTN = (By.XPATH, "//*[contains(text(), 'Close')] | //div[@id='root']/div/div/div/main/section/div/div/div[2]/div/div[2]/div/div/div/div[3]/button[2]")

    # Wellbeing
    SIDEBAR_ASSESSMENTS_TAB = (By.ID, "sidebar-nav-assessments")
    CHECK_WELLBEING_BTN = (By.ID, "check-wellbeing-btn")
    WELLBEING_ROLE_BTN = (By.ID, "wellbeing-monitor-role-1455514592968421376-btn")
    CLOSE_WELLBEING_BTN = (By.ID, "wellbeing-monitor-results-close-btn")

    def navigate_to_mh_dashboard(self):
        self.click(self.MH_CARD)

    def navigate_to_assessments_tab(self):
        self.click(self.ASSESSMENTS_TAB)
        
    def start_disc_assessment(self):
        self.click(self.RETAKE_DISC_BTN)
        self.click(self.START_DISC_BTN)
        
    def answer_disc_question(self, index: int):
        btn = (By.ID, f"btn-disc-q{index}-I")
        self.click(btn)
        
    def close_disc_assessment(self):
        self.click(self.CLOSE_DISC_BTN)

    def start_gad7_assessment(self):
        self.click(self.START_GAD7_BTN)
        
    def answer_generic_assessment_question(self):
        self.click(self.GENERIC_ANSWER_BTN)
        
    def close_generic_assessment(self):
        self.click(self.GENERIC_CLOSE_BTN)
        
    def start_phq9_assessment(self):
        self.click(self.START_PHQ9_BTN)

    def navigate_to_sidebar_assessments_tab(self):
        self.click(self.SIDEBAR_ASSESSMENTS_TAB)

    def start_wellbeing_assessment(self):
        self.click(self.CHECK_WELLBEING_BTN)
        self.click(self.WELLBEING_ROLE_BTN)

    def answer_wellbeing_question(self, question_id: str):
        self.click((By.ID, question_id))

    def close_wellbeing_assessment(self):
        self.click(self.CLOSE_WELLBEING_BTN)
