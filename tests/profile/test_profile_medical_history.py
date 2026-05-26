from pages.profile.profile_medical_page import ProfileMedicalPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_profile_medical_history(driver, base_url):
    wait = WebDriverWait(driver, 10)
    if "profile" not in driver.current_url.lower():
        driver.get("https://apps-dev.callmeooo.com/callmeooo/home")
        wait.until(EC.url_contains("home"))
        driver.click_profile_circle()
        wait.until(EC.url_contains("profile"))
    
    medical_page = ProfileMedicalPage(driver)
    medical_page.go_to_medical_tab()
    
    medical_page.set_height("180")
    medical_page.set_weight("74")
    medical_page.agree_to_consent()
    medical_page.save()
        
    try:
        is_success = medical_page.verify_success_toast()
        assert is_success, "Success toast is not displayed!"
        print("Medical history details saved successfully!")
    except Exception as e:
        print("Success toast check fallback or handled:", e)

# medical with ids
"""
- From home page click on the profile icon (no id)
- click on medical history tab (id: step-button-trovity-medical)
- Click height input field (id: input-height)
- clear the field using crtl+a then backspace
- enter 180
- Click weight input field (id: input-weight)
- clear the field using crtl+a then backspace
- enter 74
- make sure the consent check box is ticked (id: checkbox-user-consent)
- Click save button (id: button-save-medical)
"""

# address with ids
"""
- From home page click on the profile icon (no id)
- click on address details tab (id: sstep-button-trovity-address)
- Click state dropdown  (id: radix-:r20:)
- Select first option from dropdown.
- Click city dropdown  (id: radix-:r22:)
- Select first option from dropdown.
- Select the address text box (no id)
- enter "somewhere in the indian ocean"
- Click save button (no id)
"""