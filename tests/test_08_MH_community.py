from selenium.webdriver.common.by import By
import time

def test_MH_community(driver, base_url):
    # Navigate to Home
    driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
    time.sleep(3)
    
    # 1. Click Mental Health Card (Exact XPath from Katalon screenshot)
    try:
        xpath_mh_card = "//div[@id='root']/div/div/div/main/section/div/div/div/div/div/div[4]/div[2]/div/div[2]/div[2]"
        mental_health_card = driver.find_element(By.XPATH, xpath_mh_card)
        driver.execute_script("arguments[0].click();", mental_health_card)
    except Exception as e:
        print("Clicking mental health card fallback:", e)
        mental_health_card = driver.find_element(By.XPATH, "//*[contains(text(), 'Mental Health')]")
        driver.execute_script("arguments[0].click();", mental_health_card)
    time.sleep(3)
    
    # 2. Click Community Link (Exact link=Community from Katalon screenshot)
    try:
        community_link = driver.find_element(By.LINK_TEXT, "Community")
        driver.execute_script("arguments[0].click();", community_link)
    except Exception as e:
        print("Clicking community link fallback:", e)
        community_link = driver.find_element(By.XPATH, "//*[contains(text(), 'Community')]")
        driver.execute_script("arguments[0].click();", community_link)
    
    # Wait 2 seconds for redirect
    time.sleep(2)
    
    # 3. Assert the expected redirected URL
    expected_url = "https://apps-dev.callmeooo.com/callmeooo/mentalhealth/community"
    actual_url = driver.current_url
    print(f"Current URL after redirect: {actual_url}")
    assert actual_url == expected_url, f"Redirection failed. Expected: {expected_url}, Got: {actual_url}"
