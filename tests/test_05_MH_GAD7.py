from selenium.webdriver.common.by import By
import time

def test_MH_GAD7(driver, base_url):
    driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
    time.sleep(2)
    # click on mental health card
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div/div/div/div[4]/div[2]/div/div[2]/div[2]").click()
    # click on assessments tab
    driver.find_element(By.LINK_TEXT, "Assessments").click()
    # Start gad7 button
    driver.find_element(By.ID, "start-gad7-btn").click()
    # Q&A
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div/div[2]/div/div/div[2]/button").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div/div[2]/div/div/div[2]/button").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div/div[2]/div/div/div[2]/button").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div/div[2]/div/div/div[2]/button").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div/div[2]/div/div/div[2]/button").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div/div[2]/div/div/div[2]/button").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div/div[2]/div/div/div[2]/button").click()
    # close button
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div/div[2]/div/div/div/div[3]/button[2]").click()

# new ids
"""
- Click on mental health card (no id)
- Click on assessments tab (no id)
- Click start gad7 (id: start-gad7-btn)
- Click answers option for each question (no ids)
- Click x button to close (no id)
"""