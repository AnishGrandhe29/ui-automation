from selenium.webdriver.common.by import By
import time

def test_MH_Disc_test(driver, base_url):
    driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
    time.sleep(2)
    # Click mental health card
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div/div/div/div[4]/div[2]/div/div[2]/div[2]/p").click()
    # Click retake DISC button
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div[3]/div[2]/div/div/div/button/span").click()
    # Click start assessment
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div[2]/div/div/div/button").click()
    # Q&A 
    driver.find_element(By.ID, "btn-disc-q1-I").click()
    driver.find_element(By.ID, "btn-disc-q2-I").click()
    driver.find_element(By.ID, "btn-disc-q3-I").click()
    driver.find_element(By.ID, "btn-disc-q4-I").click()
    driver.find_element(By.ID, "btn-disc-q5-I").click()
    driver.find_element(By.ID, "btn-disc-q6-I").click()
    driver.find_element(By.ID, "btn-disc-q7-I").click()
    driver.find_element(By.ID, "btn-disc-q8-I").click()
    driver.find_element(By.ID, "btn-disc-q9-I").click()
    driver.find_element(By.ID, "btn-disc-q10-I").click()
    driver.find_element(By.ID, "btn-close-onboarding-modal").click()


# test with ids
"""
- open mental health card (no id)
- click retake Disc (no id)
- click start assessment (no id)
- Click answers with id: btn-disc-q1-I, btn-disc-q2-I, btn-disc-q3-I ... btn-disc-q10-I
- Click close button (id: btn-close-onboarding-modal)
"""