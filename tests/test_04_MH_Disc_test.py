from selenium.webdriver.common.by import By
import time

def test_MH_Disc_test(driver, base_url):
    driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
    time.sleep(2)
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div/div/div/div[4]/div[2]/div/div[2]/div[2]/p").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div[3]/div[2]/div/div/div/button/span").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div[2]/div/div/div/button").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div[2]/div/div/div[2]/button[2]").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div[2]/div/div/div[2]/button[2]").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div[2]/div/div/div[2]/button[2]").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div[2]/div/div/div[2]/button[2]").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div[2]/div/div/div[2]/button[2]").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div[2]/div/div/div[2]/button[2]").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div[2]/div/div/div[2]/button[2]").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div[2]/div/div/div[2]/button[2]").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div[2]/div/div/div[2]/button[2]").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div[2]/div/div/div[2]/button[2]").click()
    driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div/div/button/span").click()

