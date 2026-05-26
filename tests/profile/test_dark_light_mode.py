from pages.common.header_page import HeaderPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_dark_light_mode(driver, base_url):
    driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
    WebDriverWait(driver, 10).until(EC.url_contains("home"))
    
    header_page = HeaderPage(driver)
    header_page.toggle_theme()

# with ids
"""
- Toggle button to switch modes (id: theme-toggle-switch)
"""