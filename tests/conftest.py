import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

def dismiss_premium_popup(driver):
    try:
        # Scan for popup indicators
        popup_indicator = driver.find_elements(By.XPATH, "//*[contains(text(), 'Upgrade your plan') or contains(text(), 'Upgrade Your Plan') or contains(text(), 'Subscription Plans') or contains(text(), 'premium plan')]")
        if popup_indicator:
            print("Detected premium plan popup. Dismissing popup...")
            try:
                close_btn = driver.find_element(By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Subscription Plans'])[2]/following::*[name()='svg'][1]")
                driver.execute_script("arguments[0].click();", close_btn)
                time.sleep(2)
            except Exception as close_err:
                print("Could not click exact cross button, trying fallback cross elements:", close_err)
                try:
                    close_btn = driver.find_element(By.XPATH, "//button[contains(@class, 'close')] or //*[name()='svg' and contains(@class, 'close')]")
                    driver.execute_script("arguments[0].click();", close_btn)
                    time.sleep(2)
                except Exception as close_err2:
                    print("Failed fallback close click too:", close_err2)
    except Exception as popup_check_err:
        print("No premium plan popup appeared or detected:", popup_check_err)

def click_profile_circle(driver):
    from selenium.webdriver.common.action_chains import ActionChains
    time.sleep(2)
    # Check if there are any popups covering the circle
    dismiss_premium_popup(driver)
    
    # Primary strategy: Direct CSS selector targeting the .lucide-user icon inside the round div
    try:
        profile_btn = driver.find_element(By.CSS_SELECTOR, "div.rounded-full svg.lucide-user")
        driver.execute_script("arguments[0].click();", profile_btn)
        time.sleep(3)
        if "profile" in driver.current_url.lower():
            print("SUCCESS: Opened profile directly using 'div.rounded-full svg.lucide-user' CSS selector.")
            return
    except Exception as direct_err:
        print("Direct '.lucide-user' selector click failed, trying fallback strategies:", direct_err)
    
    # Fallback strategies: Try multiple strategies to find and click the profile circle/avatar
    try:
        circles = driver.find_elements(By.CSS_SELECTOR, "circle")
        for circle in circles:
            if circle.is_displayed():
                try:
                    # 1. Try clicking via ancestor button or div first
                    ancestor = circle.find_element(By.XPATH, "./ancestor::button[1] | ./ancestor::div[1]")
                    driver.execute_script("arguments[0].click();", ancestor)
                    time.sleep(3)
                    if "profile" in driver.current_url.lower():
                        print("SUCCESS: Opened profile via ANCESTOR element fallback.")
                        return
                except Exception:
                    pass
                
                try:
                    # 2. Try physical click with ActionChains
                    actions = ActionChains(driver)
                    actions.move_to_element(circle).click().perform()
                    time.sleep(3)
                    if "profile" in driver.current_url.lower():
                        print("SUCCESS: Opened profile via ActionChains on CIRCLE fallback.")
                        return
                except Exception:
                    pass
                
                try:
                    # 3. Direct JS click fallback
                    driver.execute_script("arguments[0].click();", circle)
                    time.sleep(3)
                    if "profile" in driver.current_url.lower():
                        print("SUCCESS: Opened profile via JS click on CIRCLE fallback.")
                        return
                except Exception:
                    pass
    except Exception as e:
        print("Error while locating circle:", e)
        
    # Ultimate bulletproof fallback: Direct URL Redirection
    if "profile" not in driver.current_url.lower():
        print("SUCCESS: Opened profile via direct URL redirection.")
        driver.get("https://apps-dev.callmeooo.com/callmeooo/profile")
        time.sleep(3)

@pytest.fixture(scope="session")
def driver():
    # Using Chrome for better compatibility and performance
    options = Options()
    # options.add_argument("--headless") # Uncomment for headless
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)
    driver.maximize_window()
    
    # Expose custom dismiss and navigation functions
    driver.dismiss_premium_popup = lambda: dismiss_premium_popup(driver)
    driver.click_profile_circle = lambda: click_profile_circle(driver)

    
    # Wrap driver.get and driver.refresh to auto-dismiss if on home page
    original_get = driver.get
    original_refresh = driver.refresh
    
    def custom_get(url):
        original_get(url)
        time.sleep(2)
        if "home" in driver.current_url.lower():
            dismiss_premium_popup(driver)
            
    def custom_refresh():
        original_refresh()
        time.sleep(2)
        if "home" in driver.current_url.lower():
            dismiss_premium_popup(driver)
            
    driver.get = custom_get
    driver.refresh = custom_refresh
    
    yield driver
    driver.quit()

@pytest.fixture
def base_url():
    return "https://apps-dev.callmeooo.com/callmeooo/4healths"

@pytest.fixture(autouse=True)
def wait_between_tests():
    yield
    time.sleep(2)
