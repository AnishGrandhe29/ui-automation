from selenium.webdriver.common.by import By
import time

def test_MH_PHQ9(driver, base_url):
    driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
    time.sleep(2)
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div/div/div/div[4]/div[2]/div/div[2]/div").click()
    driver.find_element(By.LINK_TEXT, "Assessments").click()
    # Start phq9 button
    driver.find_element(By.ID, "start-phq9-btn").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div/div[2]/div/div/div[2]/button").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div/div[2]/div/div/div[2]/button").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div/div[2]/div/div/div[2]/button").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div/div[2]/div/div/div[2]/button").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div/div[2]/div/div/div[2]/button").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div/div[2]/div/div/div[2]/button").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div/div[2]/div/div/div[2]/button").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div/div[2]/div/div/div[2]/button").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div/div[2]/div/div/div[2]/button").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div/div[2]/div/div/div/div[3]/button[2]").click()

# new ids
"""
- Click on mental health card (no id)
- Click on assessments tab (no id)
- Click start phq9 (id: start-phq9-btn)
- Click answers option for each question (no ids)
- Click x button to close (no id)
"""