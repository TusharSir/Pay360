
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options


# ==========================================
# 1. CREATE CHROME DRIVER
# ==========================================

def create_driver():

    chrome_options = Options()

    chrome_options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False
        }
    )

    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()

    return driver


# ==========================================
# 2. ADMIN LOGIN
# ==========================================

def admin_login(driver, wait):

    driver.get("https://apps.credence.in/digital-payments/")

    wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "#login-form input[name='username']")
        )
    ).send_keys("akash12345")

    driver.find_element(
        By.CSS_SELECTOR,
        "#login-form input[name='password']"
    ).send_keys("Akash@123456")

    driver.find_element(
        By.CSS_SELECTOR,
        "#login-form button[type='submit']"
    ).click()

    wait.until(
        EC.visibility_of_element_located(
            (By.ID, "logout")
        )
    )

    print("Admin login successful")


# ==========================================
# 3. OPEN MERCHANT MANAGEMENT
# ==========================================

def open_merchant_page(driver, wait):

    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//*[normalize-space(.)='Merchant management']")
        )
    ).click()

    wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//*[contains(text(), 'Search & manage records')]")
        )
    )

    print("Merchant Management page opened")


# ==========================================
# 4. SEARCH MERCHANT TEST
# ==========================================

def test_search_merchant():

    driver = create_driver()
    wait = WebDriverWait(driver, 15)

    try:

        # Admin Login
        admin_login(driver, wait)

        # Open Merchant Management
        open_merchant_page(driver, wait)

        # Enter Merchant Name
        search_field = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR,
                 "form.record-search input[aria-label='Search records']")
            )
        )

        search_field.send_keys("Pay360 Automation 1797926762")

        # Click Search
        search_button = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH,
                 "//form[contains(@class,'record-search')]//button[normalize-space()='Search']")
            )
        )

        search_button.click()

        # Verify Merchant Record
        merchant_row = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH,
                 "//table/tbody/tr[td[normalize-space()='669147']]")
            )
        )

        assert "Pay360 Automation 1797926762" in merchant_row.text

        print("Merchant Search Test: PASS")
        print("Merchant Record:", merchant_row.text)

        # Clear Search
        clear_button = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH,
                 "//form[contains(@class,'record-search')]//button[normalize-space()='Clear']")
            )
        )

        clear_button.click()

        print("Clear Search clicked successfully")

    finally:

        driver.quit()


# ==========================================
# 5. UPDATE MERCHANT STATUS TEST
# ==========================================

def test_update_merchant_status():

    driver = create_driver()
    wait = WebDriverWait(driver, 15)

    try:

        # Step 1: Admin Login
        admin_login(driver, wait)

        # Step 2: Open Merchant Management
        open_merchant_page(driver, wait)

        # Step 3: Click Update Merchant Status
        wait.until(
            EC.element_to_be_clickable(
                (By.XPATH,
                 "//button[normalize-space()='Update merchant status']")
            )
        ).click()

        # Step 4: Locate Update Status Form
        status_section = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH,
                 "//section[contains(@class,'formpanel')][.//h3[normalize-space()='Update merchant status']]")
            )
        )

        # Step 5: Enter Merchant ID
        merchant_id = status_section.find_element(
            By.CSS_SELECTOR,
            "input[name='id']"
        )

        merchant_id.send_keys("669147")

        # Step 6: Select INACTIVE
        status_dropdown = status_section.find_element(
            By.CSS_SELECTOR,
            "select[name='status']"
        )

        Select(status_dropdown).select_by_value("INACTIVE")

        # Step 7: Click Submit
        status_section.find_element(
            By.CSS_SELECTOR,
            "button[type='submit']"
        ).click()

        # Step 8: Wait for Final Application Response
        def get_final_feedback(driver):

            feedback = status_section.find_element(
                By.CSS_SELECTOR,
                "p[role='status']"
            ).text.strip()

            if feedback and "Processing request" not in feedback:
                return feedback

            return False

        response = wait.until(get_final_feedback)

        print("Merchant ID: 669147")
        print("Selected Status: INACTIVE")
        print("Application Response:", response)

        assert "success" in response.lower(), (
            f"Merchant status update failed: {response}"
        )

        print("Update Merchant Status Test: PASS")

    finally:

        driver.quit()
