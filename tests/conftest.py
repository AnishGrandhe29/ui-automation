import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def dismiss_premium_popup(driver):
    try:
        popup_indicator = driver.find_elements(By.XPATH, "//*[contains(text(), 'Upgrade your plan') or contains(text(), 'Upgrade Your Plan') or contains(text(), 'Subscription Plans') or contains(text(), 'premium plan')]")
        if popup_indicator:
            print("Detected premium plan popup. Dismissing popup...")
            try:
                close_btn_xpath = "(.//*[normalize-space(text()) and normalize-space(.)='Subscription Plans'])[2]/following::*[name()='svg'][1]"
                close_btn = WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.XPATH, close_btn_xpath)))
                driver.execute_script("arguments[0].click();", close_btn)
                WebDriverWait(driver, 5).until(EC.invisibility_of_element(close_btn))
            except Exception as close_err:
                try:
                    fallback_xpath = "//button[contains(@class, 'close')] or //*[name()='svg' and contains(@class, 'close')]"
                    close_btn = WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.XPATH, fallback_xpath)))
                    driver.execute_script("arguments[0].click();", close_btn)
                    WebDriverWait(driver, 5).until(EC.invisibility_of_element(close_btn))
                except Exception as close_err2:
                    pass
    except Exception:
        pass

def click_profile_circle(driver):
    from selenium.webdriver.common.action_chains import ActionChains
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "body")))
    dismiss_premium_popup(driver)
    try:
        profile_btn = WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "div.rounded-full svg.lucide-user")))
        driver.execute_script("arguments[0].click();", profile_btn)
        WebDriverWait(driver, 10).until(EC.url_contains("profile"))
        return
    except Exception:
        pass
    try:
        circles = driver.find_elements(By.CSS_SELECTOR, "circle")
        for circle in circles:
            if circle.is_displayed():
                try:
                    ancestor = circle.find_element(By.XPATH, "./ancestor::button[1] | ./ancestor::div[1]")
                    driver.execute_script("arguments[0].click();", ancestor)
                    WebDriverWait(driver, 5).until(EC.url_contains("profile"))
                    return
                except Exception:
                    pass
                try:
                    actions = ActionChains(driver)
                    actions.move_to_element(circle).click().perform()
                    WebDriverWait(driver, 5).until(EC.url_contains("profile"))
                    return
                except Exception:
                    pass
                try:
                    driver.execute_script("arguments[0].click();", circle)
                    WebDriverWait(driver, 5).until(EC.url_contains("profile"))
                    return
                except Exception:
                    pass
    except Exception:
        pass
        
    if "profile" not in driver.current_url.lower():
        driver.get("https://apps-dev.callmeooo.com/callmeooo/profile")
        WebDriverWait(driver, 10).until(EC.url_contains("profile"))

def _create_browser():
    options = Options()
    # options.add_argument("--headless") # Uncomment for headless parallel execution
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)
    driver.maximize_window()
    driver.dismiss_premium_popup = lambda: dismiss_premium_popup(driver)
    driver.click_profile_circle = lambda: click_profile_circle(driver)
    
    original_get = driver.get
    original_refresh = driver.refresh
    
    def custom_get(url):
        original_get(url)
        WebDriverWait(driver, 10).until(lambda d: d.execute_script('return document.readyState') == 'complete')
        if "home" in driver.current_url.lower():
            dismiss_premium_popup(driver)
            
    def custom_refresh():
        original_refresh()
        WebDriverWait(driver, 10).until(lambda d: d.execute_script('return document.readyState') == 'complete')
        if "home" in driver.current_url.lower():
            dismiss_premium_popup(driver)
            
    driver.get = custom_get
    driver.refresh = custom_refresh
    return driver

@pytest.fixture(scope="function")
def unauth_driver():
    """Isolated, unauthenticated driver for auth tests to prevent session contamination."""
    driver = _create_browser()
    yield driver
    driver.quit()

@pytest.fixture(scope="session")
def driver(base_url):
    """Session-scoped driver that auto-logs in for parallel workers."""
    driver = _create_browser()
    
    try:
        from utils.config import Config
        from pages.auth.login_page import LoginPage
        print(f"Worker session starting. Auto-logging in with {Config.TEST_USER}...")
        login_page = LoginPage(driver)
        login_page.go_to_login(base_url)
        login_page.perform_login(Config.TEST_USER, Config.TEST_PASSWORD)
        login_page.wait_for_home_redirect()
    except Exception as e:
        print("Worker auto-login failed. Tests dependent on auth may fail:", e)
        
    yield driver
    driver.quit()

@pytest.fixture(scope="session")
def base_url():
    return "https://apps-dev.callmeooo.com/callmeooo/4healths"

@pytest.fixture(autouse=True)
def wait_between_tests():
    yield

