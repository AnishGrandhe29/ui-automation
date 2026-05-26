from pages.cyber_health.cyber_health_page import CyberHealthPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_CH_pwned_password(driver, base_url):
    driver.get("https://apps-dev.callmeooo.com/callmeooo/profile")
    WebDriverWait(driver, 10).until(EC.url_contains("profile"))
    driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
    WebDriverWait(driver, 10).until(EC.url_contains("home"))
    
    ch_page = CyberHealthPage(driver)
    
    # Click Cyber Health card
    ch_page.navigate_to_cyber_health()
    
    # Check password
    ch_page.check_password_pwned("Anuj@123")
    
    # Wait for result and check another password button
    assert ch_page.is_check_another_button_visible(), "Check another button is not visible"
