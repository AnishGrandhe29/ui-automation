from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import os
import re
from utils.csv_utils import CSVUtils
from utils.config import Config

def test_register(driver, base_url):
    driver.get(base_url)
    time.sleep(1.5)
    
    # 1. Click Register button
    try:
        register_btn = driver.find_element(By.XPATH, "//button[@id='lp-register-button'] or //button[contains(text(), 'Register')]")
        driver.execute_script("arguments[0].click();", register_btn)
    except:
        register_btn = driver.find_element(By.XPATH, "//div[contains(@class, 'flex')]//button[2]")
        driver.execute_script("arguments[0].click();", register_btn)
        
    time.sleep(0.5) 
    
    # Helper to clear and send keys
    def clear_and_send(element, text):
        element.click()
        element.send_keys(Keys.CONTROL + "a")
        element.send_keys(Keys.BACKSPACE)
        element.send_keys(text)

    # 2. Fill Form
    first_name_input = driver.find_element(By.NAME, "firstName")
    clear_and_send(first_name_input, "Test")
    
    last_name_input = driver.find_element(By.NAME, "lastName")
    clear_and_send(last_name_input, "User")
    
    # Determine sequential mobile and email
    seq_file = os.path.join(os.path.dirname(__file__), "seq.txt")
    if os.path.exists(seq_file):
        with open(seq_file, "r") as f:
            try:
                file_seq = int(f.read().strip())
                # Sync with the env series. If prefix changed or stored seq is smaller than start series, use env series.
                if str(file_seq)[:5] == str(Config.REG_MOBILE_START_SERIES)[:5] and file_seq >= Config.REG_MOBILE_START_SERIES:
                    seq = file_seq
                else:
                    seq = Config.REG_MOBILE_START_SERIES
            except ValueError:
                seq = Config.REG_MOBILE_START_SERIES
    else:
        seq = Config.REG_MOBILE_START_SERIES
    
    # 3x Retry loop to handle mobile already exists collision
    registered_successfully = False
    for attempt in range(3):
        mobile = str(seq)
        email = f"user{mobile}@mailinator.com"
        print(f"Registration Attempt {attempt+1} with Mobile: {mobile}, Email: {email}")
        
        email_input = driver.find_element(By.NAME, "email")
        clear_and_send(email_input, email)
        
        mobile_input = driver.find_element(By.NAME, "mobile")
        clear_and_send(mobile_input, mobile)
        
        time.sleep(0.5)
        
        # Click Create Account simulating a real mouse click using ActionChains
        from selenium.webdriver.common.action_chains import ActionChains
        try:
            create_btn = driver.find_element(By.XPATH, "//div[@id='lp-root']/div[2]/div/div/div[2]/div[3]/button")
            actions = ActionChains(driver)
            actions.move_to_element(create_btn).click().perform()
        except Exception as click_err:
            print("ActionChains click failed on primary XPath, attempting fallback button:", click_err)
            try:
                create_btn = driver.find_element(By.XPATH, "//button[contains(text(), 'Create Account')]")
                actions = ActionChains(driver)
                actions.move_to_element(create_btn).click().perform()
            except Exception as fallback_err:
                print("ActionChains fallback click failed, executing JS click as final resort:", fallback_err)
                create_btn = driver.find_element(By.XPATH, "//button[contains(text(), 'Create Account')]")
                driver.execute_script("arguments[0].click();", create_btn)
            
        time.sleep(0.5)
        
        # Check if "already exists" error is displayed on the screen
        try:
            # Locate any element containing the already exists text
            error_elem = driver.find_element(By.XPATH, "//*[contains(text(), 'already exists') or contains(text(), 'mobileNumber')]")
            if error_elem.is_displayed():
                print(f"Collision detected on attempt {attempt+1}: '{error_elem.text}'. Incrementing sequence and retrying...")
                seq += 1
                continue
        except Exception:
            # Succeeded - no error element displayed
            print(f"Registration succeeded on attempt {attempt+1} with Mobile: {mobile}, Email: {email}")
            registered_successfully = True
            break
            
    if not registered_successfully:
        raise Exception("Failed to register after 3 attempts due to 'mobileNumber already exists' collision!")
        
    # Increment and save for the next run
    with open(seq_file, "w") as f:
        f.write(str(seq + 1))
        
    # Save current user for subsequent tests
    current_user_file = os.path.join(os.path.dirname(__file__), "current_user.txt")
    with open(current_user_file, "w") as f:
        f.write(mobile)
    
    # 4. Handle redirect/confirmation popup after registration if present
    try:
        popup_btn = driver.find_element(By.XPATH, "//div[@id='lp-root']/div[2]/div/div/div/div/div/button")
        driver.execute_script("arguments[0].click();", popup_btn)
        time.sleep(1)
    except Exception as e:
        print("No post-registration confirmation popup button found or needed:", e)

    # Capture Keycloak auth URL to return to it later
    auth_url = driver.current_url
    print(f"Captured Auth URL: {auth_url}")
    
    # 5. Go to Mailinator in a new tab to fetch the temporary password
    driver.execute_script("window.open('');")
    driver.switch_to.window(driver.window_handles[1])
    
    driver.get("https://www.mailinator.com/")
    time.sleep(2)
    
    inbox_name = f"user{mobile}"
    search_input = driver.find_element(By.ID, "search")
    search_input.clear()
    search_input.send_keys(inbox_name)
    driver.find_element(By.XPATH, "//button[@value='Search for public inbox for free']").click()
    time.sleep(2)
    
    temp_pass = None
    # Keep refreshing after 10 seconds for up to 1 min (6 attempts)
    for attempt in range(6):
        try:
            # Locate cell containing "ooO welcomes you"
            email_td = driver.find_element(By.XPATH, "//td[contains(text(), 'ooO welcomes you') or contains(text(), 'welcomes you') or contains(text(), 'Welcome') or contains(text(), 'ooO')]")
            email_td.click()
            time.sleep(1)
            break
        except Exception as e:
            print(f"Attempt {attempt+1}: Welcome email not found yet. Waiting 10 seconds before refresh...")
            time.sleep(5)
            try:
                inbox_input = driver.find_element(By.ID, "inbox_field")
                inbox_input.clear()
                inbox_input.send_keys(inbox_name)
                driver.find_element(By.XPATH, "//button[@onclick=\"subInbox($('#inbox_field').val());\"]").click()
                time.sleep(0.5)
            except Exception as refresh_err:
                print("Failed to click relocated GO button, refreshing page instead:", refresh_err)
                driver.refresh()
                time.sleep(1.5)
            
    # Switch to iframe to extract password
    try:
        driver.switch_to.frame("html_msg_body")
        
        # Exact password cell XPath from Katalon screenshot
        try:
            pass_element = driver.find_element(By.XPATH, "//*[normalize-space(text())='Password:']/following::td[1]")
            temp_pass = pass_element.text.strip()
        except Exception as e:
            print("Could not find password via exact XPath, using regex backup:", e)
            body_text = driver.find_element(By.TAG_NAME, "body").text
            match = re.search(r'password\s*(?:is)?\s*[:\-]?\s*([A-Za-z0-9@#\$\%]+)', body_text, re.IGNORECASE)
            if match:
                temp_pass = match.group(1).strip()
            else:
                words = re.findall(r'\b[A-Za-z0-9@#\$\%]{8,20}\b', body_text)
                temp_pass = words[0] if words else None
                
        driver.switch_to.default_content()
    except Exception as e:
        print("Failed to parse email iframe:", e)
        driver.switch_to.default_content()
        
    assert temp_pass is not None, "Failed to parse temporary password from Mailinator welcome email!"
    print(f"Retrieved Temporary Password: {temp_pass}")
    
    # Close Mailinator tab and switch back to the first tab
    driver.close()
    driver.switch_to.window(driver.window_handles[0])
    
    # Log the email and phone number we registered
    print(f"\n=============================================")
    print(f"REGISTERED USER LOG DETAILS:")
    print(f"Email: {email}")
    print(f"Phone Number: {mobile}")
    print(f"Temporary Password: {temp_pass}")
    print(f"=============================================\n")
    
    # Navigate back to base URL, refresh, click login, and proceed
    print("Navigating back to base URL, refreshing, and clicking login button...")
    driver.get(base_url)
    time.sleep(2)
    driver.refresh()
    time.sleep(3)
    
    try:
        login_btn = driver.find_element(By.ID, "lp-login-button")
        driver.execute_script("arguments[0].click();", login_btn)
    except Exception as e:
        print("Could not click lp-login-button directly, attempting text search:", e)
        login_btn = driver.find_element(By.XPATH, "//button[contains(text(), 'Login') or @id='lp-login-button']")
        driver.execute_script("arguments[0].click();", login_btn)
        
    time.sleep(4)
    
    # 7. Fill Keycloak credentials
    username_field = driver.find_element(By.ID, "username")
    username_field.clear()
    username_field.send_keys(mobile)
    
    password_field = driver.find_element(By.ID, "password")
    password_field.clear()
    password_field.send_keys(temp_pass)
    
    driver.find_element(By.ID, "kc-login").click()
    time.sleep(4)
    
    # 8. Handle Password Update / Reset prompt
    try:
        new_pass_field = driver.find_element(By.ID, "password-new")
        confirm_pass_field = driver.find_element(By.ID, "password-confirm")
        new_pass_field.send_keys("Test@123")
        confirm_pass_field.send_keys("Test@123")
        
        # Submit the password update form using ActionChains simulated mouse click
        from selenium.webdriver.common.action_chains import ActionChains
        try:
            submit_btn = driver.find_element(By.XPATH, "//input[@type='submit' or @value='Submit'] or @id='kc-submit']")
            actions = ActionChains(driver)
            actions.move_to_element(submit_btn).click().perform()
        except Exception as submit_err:
            print("ActionChains submit failed, trying fallback click:", submit_err)
            try:
                submit_btn = driver.find_element(By.XPATH, "//*[@id='kc-submit' or @type='submit']")
                driver.execute_script("arguments[0].click();", submit_btn)
            except Exception as final_err:
                print("Fallback submit click failed:", final_err)
                submit_btn = driver.find_element(By.ID, "kc-submit")
                submit_btn.click()
        time.sleep(5)
    except Exception as e:
        print("No password reset prompt appeared or handled:", e)
        
    # 9. Verify automatic redirection to home page
    time.sleep(5)
    current_url = driver.current_url.lower()
    print(f"Current URL after login: {current_url}")
    assert "home" in current_url, f"Expected to be redirected to home page, but currently at: {driver.current_url}"
    
    # Check for "Upgrade your plan" / Premium plan popup and dismiss it if shown
    try:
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
    
    # 10. Log successful registration to CSV
    user_data = {
        "First_Name": "Test",
        "Last_Name": "User",
        "Email": email,
        "Mobile": mobile
    }
    csv_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "registered_users.csv")
    CSVUtils.append_user_to_csv(csv_file, user_data)
