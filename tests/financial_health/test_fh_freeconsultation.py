from pages.financial_health.fh_free_consultation_page import FHFreeConsultationPage
from selenium.webdriver.support.ui import WebDriverWait

def test_fh_freeconsultation(driver, base_url):
    print("Starting Financial Health Free Consultation test...")
    
    fh_page = FHFreeConsultationPage(driver)
    fh_page.enter_financial_health(base_url)
    
    print("Clicking 'Free Consultation' on the left sidebar...")
    fh_page.navigate_sidebar("free-consultation")
    
    wait = WebDriverWait(driver, 10)
    wait.until(lambda d: "buy-policy" in d.current_url.lower() or "free-consultation" in d.current_url.lower())
    assert "buy-policy" in driver.current_url.lower() or "free-consultation" in driver.current_url.lower(), f"Not on the Free Consultation page! Current URL: {driver.current_url}"

    print("Locating Health Insurance card and clicking 'GET A CALLBACK'...")
    fh_page.click_get_callback()
    
    print("Waiting for 'Request Callback' success dialog to appear...")
    fh_page.click_okay_on_success_dialog()
    print("SUCCESS: Free Consultation Callback requested and acknowledged successfully!")

"""
financial health ( Home Screen) (ID is missing)
sidebar-nav-free-consultation (id is there)
Get A Callback (ID is missing)
Okay button (ID is missing )
"""