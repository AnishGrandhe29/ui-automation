from selenium.webdriver.common.by import By
import time

def test_MH_wellbeing(driver, base_url):
    driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
    time.sleep(2)
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div/div/div/div[4]/div[2]/div/div[2]/div[2]").click()
    driver.find_element(By.ID, "sidebar-nav-assessments").click()
    driver.find_element(By.ID, "check-wellbeing-btn").click()
    driver.find_element(By.ID, "wellbeing-monitor-role-1455514592968421376-btn").click()
    driver.find_element(By.ID, "wellbeing-monitor-question-1455537647569694720-option-O5-btn").click()
    driver.find_element(By.ID, "wellbeing-monitor-question-1455537647573889024-option-O5-btn").click()
    driver.find_element(By.ID, "wellbeing-monitor-question-1455537647573889025-option-O5-btn").click()
    driver.find_element(By.ID, "wellbeing-monitor-question-1455537647573889026-option-O5-btn").click()
    driver.find_element(By.ID, "wellbeing-monitor-question-1455537647573889027-option-O5-btn").click()
    driver.find_element(By.ID, "wellbeing-monitor-results-close-btn").click()

# with ids
"""
- Click on mental health card. (no id)
- Click on the assessments tab (id: sidebar-nav-assessments)
- Click on check wellbeing button (id: check-wellbeing-btn)
- Click on the role (id: wellbeing-monitor-role-1455514592968421376-btn)
- Q&A (wellbeing-monitor-question-1455537647569694720-option-O5-btn, wellbeing-monitor-question-1455537647573889024-option-O5-btn, wellbeing-monitor-question-1455537647573889025-option-O5-btn, wellbeing-monitor-question-1455537647573889026-option-O5-btn, wellbeing-monitor-question-1455537647573889027-option-O5-btn)
- Click close button (id: wellbeing-monitor-results-close-btn)
"""