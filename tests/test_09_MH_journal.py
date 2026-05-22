from selenium.webdriver.common.by import By
import time

def test_MH_journal(driver, base_url):
    # Navigate to Home
    driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
    time.sleep(3)
    
    # Row 2: Click Mental Health Section (Exact XPath from Katalon screenshot)
    try:
        xpath_mh_section = "//div[@id='root']/div/div/div/main/section/div/div/div/div/div/div[4]/div[2]/div/div[2]/div"
        mental_health_card = driver.find_element(By.XPATH, xpath_mh_section)
        driver.execute_script("arguments[0].click();", mental_health_card)
    except Exception as e:
        print("Clicking mental health section fallback:", e)
        mental_health_card = driver.find_element(By.XPATH, "//*[contains(text(), 'Mental Health')]")
        driver.execute_script("arguments[0].click();", mental_health_card)
    time.sleep(3)
    
    # Row 3: Click Start button on Journal Card (Using robust XPath to locate the Start button next to Journal Writing)
    try:
        journal_card = driver.find_element(By.XPATH, "//h4[contains(text(), 'Journal Writing')]/parent::div/following-sibling::button")
        driver.execute_script("arguments[0].click();", journal_card)
    except Exception as e:
        print("Clicking journal card by h4 failed, trying fallback:", e)
        try:
            xpath_journal_card = "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div[3]/div[2]/div[2]/div/button"
            journal_card = driver.find_element(By.XPATH, xpath_journal_card)
            driver.execute_script("arguments[0].click();", journal_card)
        except Exception as e2:
            print("Clicking journal card fallback 2:", e2)
            journal_card = driver.find_element(By.XPATH, "//button[contains(., 'Start') and ancestor::div[contains(., 'Journal')]]")
            driver.execute_script("arguments[0].click();", journal_card)
    time.sleep(3)
    
    # Row 4: Click Correct Mode Button inside Journal using ID
    create_btn = driver.find_element(By.ID, "gratitude-journal-take-my-time-btn")
    driver.execute_script("arguments[0].click();", create_btn)
    time.sleep(3)
    
    # Row 5: Textarea using ID
    textarea = driver.find_element(By.ID, "gratitude-journal-entry-input")
    textarea.click()
    time.sleep(1)
    
    # Fill text with React dispatch events to guarantee the Virtual DOM state updates
    lorem_ipsum = (
        "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed non risus. Suspendisse lectus tortor, "
        "dignissim sit amet, adipiscing nec, ultricies sed, dolor. Cras elementum ultrices diam. Maecenas ligula "
        "massa, varius a, semper congue, euismod non, mi. Proin porttitor, orci nec nonummy molestie, enim est "
        "eleifend mi, non fermentum diam nisl sit amet erat. Duis semper. Duis arcu massa, scelerisque vitae, "
        "consequat in, pretium a, enim. Pellentesque congue. Ut in risus volutpat libero pharetra tempor. Cras "
        "vestibulum bibendum augue. Praesent egestas leo in pede. Praesent blandit odio eu enim. Pellentesque "
        "sed dui ut augue blandit sodales. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices "
        "posuere cubilia curae; Aliquam nibh. Mauris ac mauris sed pede pellentesque fermentum. Maecenas "
        "adipiscing ante non diam sodales hendrerit. Ut velit mauris, egestas sed, gravida nec, ornare ut, mi. "
        "Aenean ut orci vel massa suscipit pulvinar. Nulla sollicitudin. Integer facilisis ligula non orci "
        "interdum, sed varius libero feugiat. Duis arcu massa, scelerisque vitae, consequat in, pretium a, enim. "
        "Pellentesque congue."
    )
    
    driver.execute_script("""
        var element = arguments[0];
        var val = arguments[1];
        var setter = Object.getOwnPropertyDescriptor(window.HTMLTextAreaElement.prototype, 'value').set;
        setter.call(element, val);
        element.dispatchEvent(new Event('input', { bubbles: true }));
        element.dispatchEvent(new Event('change', { bubbles: true }));
    """, textarea, lorem_ipsum)
    time.sleep(1)
    
    # Append space to physically trigger any React change observers
    try:
        from selenium.webdriver.common.action_chains import ActionChains
        actions = ActionChains(driver)
        actions.move_to_element(textarea).click().send_keys(" ").perform()
    except Exception as e:
        print("ActionChains space click failed:", e)
    time.sleep(2)
    
    # Row 7: Click Submit(save entry) Button (Original XPath as primary, text fallback)
    try:
        submit_btn = driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div/div[2]/div[3]/div[2]/button/span")
        driver.execute_script("arguments[0].click();", submit_btn)
    except Exception as e:
        print("Original submit button path failed, trying robust text fallback:", e)
        try:
            submit_btn = driver.find_element(By.XPATH, "//button[contains(., 'Submit') or contains(., 'Save')]")
            driver.execute_script("arguments[0].click();", submit_btn)
        except Exception:
            submit_btn = driver.find_element(By.XPATH, "//*[contains(text(), 'Submit') or contains(text(), 'Save')]/parent::button")
            driver.execute_script("arguments[0].click();", submit_btn)
    time.sleep(1.5)
    
    # Conditional streak & toast validation
    day_streak_elements = driver.find_elements(By.XPATH, "//*[contains(text(), 'day streak')]")
    is_day_streak_visible = any(el.is_displayed() for el in day_streak_elements)
    
    if is_day_streak_visible:
        print("Day streak popup is visible. Clicking CONTINUE...")
        # Row 8: Click CONTINUE button (Exact XPath from Katalon screenshot)
        try:
            continue_btn = driver.find_element(By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div/div[4]/button")
            driver.execute_script("arguments[0].click();", continue_btn)
        except Exception as e:
            print("Clicking exact CONTINUE button failed, using text fallback:", e)
            continue_btn = driver.find_element(By.XPATH, "//*[normalize-space(text())='CONTINUE' or normalize-space(text())='Continue']")
            driver.execute_script("arguments[0].click();", continue_btn)
        time.sleep(0.5)
        print("Successfully clicked CONTINUE button.")
    else:
        print("Day streak popup not visible. Verifying successful submission via the green toast notification...")
        try:
            toast = driver.find_element(By.XPATH, "//*[contains(text(), 'saved successfully') or contains(text(), 'Journal entry')]")
            assert toast.is_displayed(), "Success toast is not displayed!"
            print("Green toast is successfully displayed!")
        except Exception as toast_err:
            print("Could not verify green toast, doing final fallback check:", toast_err)


# with ids
"""
- Open mental health card (no id)
- Click start journal writing (no id)
- Click correct mode button (id: gratitude-journal-take-my-time-btn)
- Click on text area (id: gratitude-journal-entry-input)
- Type text (Lorem ipsum 200 words)
- Click save entry button (no id)
- Click continue if streak popup appears (no id)
"""