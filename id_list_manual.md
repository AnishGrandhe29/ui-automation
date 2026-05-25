# Missing Element IDs and Dynamic Radix IDs in Automation Tests

This document catalogs all user interface elements (buttons, dropdowns, text fields, etc.) interacted with in the test suite that are missing a unique static ID. Replacing these relative/dynamic selectors with static IDs will significantly improve the stability, speed, and maintainability of the automation tests.

---

## 1. Global / Header Elements
These elements are accessed globally across multiple tests (via helpers or shared functions in `conftest.py`).

| Element Name | Current Selector(s) | Description |
| :--- | :--- | :--- |
| **Profile Circle / Avatar** | `By.CSS_SELECTOR, "div.rounded-full svg.lucide-user"`<br>`By.CSS_SELECTOR, "circle"` | Avatar/profile icon in the top navigation bar used to open the profile page. |
| **Premium Plan Popup Close** | `By.XPATH, "(.//*[normalize-space(text()) and normalize-space(.)='Subscription Plans'])[2]/following::*[name()='svg'][1]"`<br>`By.XPATH, "//button[contains(@class, 'close')]"` | Close/dismiss button ('X') on the Premium Upgrade subscription popup. |

---

## 2. Page-Specific Elements

### Registration (`test_01_register.py`)
| Element Name | Current Selector(s) | Description |
| :--- | :--- | :--- |
| **Create Account Button** | `By.XPATH, "//div[@id='lp-root']/div[2]/div/div/div[2]/div[3]/button"`<br>`By.XPATH, "//button[contains(text(), 'Create Account')]"` | The submit button for the registration form. |
| **Post-Reg Popup Close** | `By.XPATH, "//div[@id='lp-root']/div[2]/div/div/div/div/div/button"` | Close/confirm button on the post-registration success popup. |
| **Keycloak Submit (Fallback)** | `By.XPATH, "//input[@type='submit' or @value='Submit'] or @id='kc-submit'"` | Password update/reset form submit button on the Keycloak side. |

### Home / Category Cards (`test_03_CH_pwned_password.py`, `test_04_MH_Disc_test.py`, etc.)
| Element Name | Current Selector(s) | Description |
| :--- | :--- | :--- |
| **Cyber Health Card** | `By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div/div/div/div[4]/div[4]/div/div[2]/div[2]/p"` | Navigates to the Cyber Health section from the Home screen. |
| **Mental Health Card** | `By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div/div/div/div[4]/div[2]/div/div[2]/div[2]/p"`<br>`By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div/div/div/div[4]/div[2]/div/div[2]/div"` | Navigates to the Mental Health section from the Home screen. |
| **Financial Health Card** | `By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div/div/div/div[4]/div[2]/div/div[2]/div[2]/p"`<br>`By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div/div/div/div[4]/div[2]/div/div[2]/div"` | Navigates to the Financial Health section from the Home screen. |
| **Rabbit and Turtle tabs** | `By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/section/div[2]/div/button"`<br>`By.XPATH, "//*[contains(text(), 'Chat with') or contains(text(), 'Assistant')]"` | Navigates to the Chatbot page from the Home screen. |

### Mental Health Section (`test_04_MH_Disc_test.py` to `test_11_MH_wellbeing.py`)
| Element Name | Current Selector(s) | Description |
| :--- | :--- | :--- |
| **Retake DISC** | `By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div[3]/div[2]/div/div/div/button/span"` | Initiates retaking the DISC assessment on the Mental Health main page. |
| **Start DISC Assessment** | `By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div[2]/div/div/div/button"` | Button to start the actual DISC test questions. |
| **Assessments Tab** | `By.LINK_TEXT, "Assessments"` | Tab link to navigate to the assessments list page. |
| **GAD-7 Answer Option** | `By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div/div[2]/div/div/div[2]/button"` | Multiple-choice options for the GAD-7 questions. |
| **GAD-7 Post-Assess Close** | `By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div/div[2]/div/div/div/div[3]/button[2]"` | Button to close/submit after completing GAD-7. |
| **PHQ-9 Answer Option** | `By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div/div[2]/div/div/div[2]/button"` | Multiple-choice options for the PHQ-9 questions. |
| **PHQ-9 Post-Assess Close** | `By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div/div[2]/div/div/div/div[3]/button[2]"` | Button to close/submit after completing PHQ-9. |
| **Start Box Breathing** | `By.XPATH, "//h4[contains(text(), 'Box Breathing')]/parent::div/following-sibling::button"`<br>`By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div[3]/div[2]/div/div/div[3]/div/button"` | Initiates Box Breathing from the Mental Health page. |
| **Start Journal Writing** | `By.XPATH, "//h4[contains(text(), 'Journal Writing')]/parent::div/following-sibling::button"`<br>`By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div[3]/div[2]/div[2]/div/button"` | Initiates the Journal Writing feature. |
| **Save/Submit Journal** | `By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div/div[2]/div[3]/div[2]/button/span"`<br>`By.XPATH, "//button[contains(., 'Submit') or contains(., 'Save')]"` | Saves/submits the current journal entry. |
| **Continue Streak** | `By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[3]/div/div/div[4]/button"`<br>`By.XPATH, "//*[normalize-space(text())='CONTINUE']"` | Dismisses the streak popup after journal submission. |
| **Start Meditation** | `By.XPATH, "//h4[contains(text(), 'Meditation')]/parent::div/following-sibling::button"`<br>`By.XPATH, "//div[@id='root']/div/div/div/main/section/div/div/div[2]/div[3]/div/div[2]/div/div/button"` | Initiates the Meditation feature. |
| **Play/Start Meditation Session** | `By.XPATH, "//button[contains(@class, 'bg-[#8b5cf6]')]"` | Plays/starts the timer/audio in the meditation session view. |
| **Pause Meditation Session** | `By.XPATH, "//button[contains(@class, 'bg-[#8b5cf6]')]"` | Pauses the active meditation session timer. |
| **Close Meditation (X)** | `By.XPATH, "//button[text()='X' or contains(@class, 'right-6')]" ` | Closes the meditation session interface. |
| **Meditation Kill Anyway** | `By.XPATH, "//button[contains(text(), 'Kill') or contains(@id, 'kill')]"` | Confirms exit/kill during active meditation session. |

---

## 3. Profile Section Dropdowns and Radix-generated Dynamic IDs
Dropdown trigger elements in the profile forms utilize React Radix UI components, which generate sequential, dynamic IDs (e.g., `radix-:ro:`, `radix-:rq:`, `radix-:rd:`, etc.) that change upon page re-renders or navigation. These require static replacement IDs.

| Form Tab | Field / Element | Dynamic Radix ID(s) / Current Fallback | Dropdown Options Selector |
| :--- | :--- | :--- | :--- |
| **Personal Details** | Gender Dropdown | `radix-:ro:` | `//div[@role='option' or contains(@class, 'option')]` (no ID) |
| **Personal Details** | Marital Status Dropdown | `radix-:rq:` | `//div[@role='option' or contains(@class, 'option')]` (no ID) |
| **Finance Details** | Employment Type Dropdown | `radix-:r1l:` | `//div[@role='option' or contains(@class, 'option')]` (no ID) |
| **Finance Details** | Any Loans Dropdown | `radix-:r1n:` | `//div[@role='option' or contains(@class, 'option')]` (no ID) |
| **Address Details** | State Dropdown | `radix-:rd:`, `radix-:r20:`<br>Fallback: `//label[contains(text(), 'State')]/..//button` | `//*[@role='menuitem' or @role='option' or contains(@class, 'cursor-pointer')]` (no ID) |
| **Address Details** | City Dropdown | `radix-:r9:`, `radix-:r22:`<br>Fallback: `//label[contains(text(), 'City')]/..//button` | `//*[@role='menuitem' or @role='option' or contains(@class, 'cursor-pointer')]` (no ID) |
| **Address Details** | Address Textarea | *No ID*<br>Fallback: `//textarea[@name='address']` | *N/A (Text Input)* |
| **Address Details** | Address Save Button | *No ID*<br>Fallback: `//form//button[contains(@class, 'inline-flex')]` | *N/A (Submit Button)* |
