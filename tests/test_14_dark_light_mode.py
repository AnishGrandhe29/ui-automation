from selenium.webdriver.common.by import By
import time

def test_dark_light_mode(driver, base_url):
    driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
    time.sleep(3)
    
    # Toggle button to switch modes using ID
    toggle_btn = driver.find_element(By.ID, "theme-toggle-switch")
    driver.execute_script("arguments[0].click();", toggle_btn)
    time.sleep(1.5)


# with ids
"""
- Toggle button to switch modes (id: theme-toggle-switch)
"""