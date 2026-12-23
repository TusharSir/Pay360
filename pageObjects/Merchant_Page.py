
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


class Merchant_Page_Class:

    # ==========================================
    # LOGIN LOCATORS
    # ==========================================

    username = (
        By.CSS_SELECTOR,
        "#login-form input[name='username']"
    )

    password = (
        By.CSS_SELECTOR,
        "#login-form input[name='password']"
    )

    login_button = (
        By.CSS_SELECTOR,
        "#login-form button[type='submit']"
    )

    logout = (By.ID, "logout")

    # ==========================================
    # MERCHANT MANAGEMENT LOCATORS
    # ==========================================

    merchant_menu = (
        By.XPATH,
        "//*[normalize-space(.)='Merchant management']"
    )

    page_heading = (
        By.XPATH,
        "//h1[normalize-space()='Merchant management']"
    )

    # ==========================================
    # SEARCH MERCHANT LOCATORS
    # ==========================================

    search_field = (
        By.CSS_SELECTOR,
        "form.record-search input[aria-label='Search records']"
    )

    search_button = (
        By.XPATH,
        "//form[contains(@class,'record-search')]//button[normalize-space()='Search']"
    )

    clear_button = (
        By.XPATH,
        "//form[contains(@class,'record-search')]//button[normalize-space()='Clear']"
    )

    # ==========================================
    # UPDATE STATUS LOCATORS
    # ==========================================

    update_status_button = (
        By.XPATH,
        "//button[normalize-space()='Update merchant status']"
    )

    status_dialog = (
        By.XPATH,
        "//dialog[@aria-label='Update merchant status']"
    )

    merchant_id = (
        By.CSS_SELECTOR,
        "input[name='id']"
    )

    status_dropdown = (
        By.CSS_SELECTOR,
        "select[name='status']"
    )

    submit_button = (
        By.XPATH,
        ".//button[@type='submit']"
    )

    status_message = (
        By.CSS_SELECTOR,
        "p[role='status']"
    )

    close_button = (
        By.XPATH,
        ".//button[normalize-space()='Close']"
    )

    # ==========================================
    # CONSTRUCTOR
    # ==========================================

    def __init__(self, driver):

        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    # ==========================================
    # LOGIN METHODS
    # ==========================================

    def open_application(self):

        self.driver.get(
            "https://apps.credence.in/digital-payments/"
        )

    def is_logged_in(self):

        elements = self.driver.find_elements(*self.logout)

        return any(
            element.is_displayed()
            for element in elements
        )

    def enter_username(self, name):

        element = self.wait.until(
            EC.element_to_be_clickable(self.username)
        )

        element.send_keys(name)

    def enter_password(self, pwd):

        element = self.wait.until(
            EC.element_to_be_clickable(self.password)
        )

        element.send_keys(pwd)

    def click_login(self):

        self.wait.until(
            EC.element_to_be_clickable(self.login_button)
        ).click()

    def verify_login(self):

        try:

            self.wait.until(
                EC.visibility_of_element_located(self.logout)
            )

            return "Pass"

        except Exception:

            return "Fail"

    # ==========================================
    # MERCHANT MANAGEMENT METHODS
    # ==========================================

    def click_merchant_menu(self):

        # Wait for merchant menu
        menu = self.wait.until(
            EC.element_to_be_clickable(self.merchant_menu)
        )

        # Scroll menu into view
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            menu
        )

        menu.click()

        print("Merchant Management Menu Clicked")

    def verify_merchant_page(self):

        try:

            # Wait for actual page heading
            WebDriverWait(self.driver, 30).until(
                EC.visibility_of_element_located(
                    self.page_heading
                )
            )

            print("Merchant Management Page Verified")

            return "Pass"

        except Exception as e:

            print("Merchant Page Verification Failed:", e)

            return "Fail"

    # ==========================================
    # SEARCH MERCHANT METHODS
    # ==========================================

    def enter_merchant_name(self, name):

        field = self.wait.until(
            EC.visibility_of_element_located(self.search_field)
        )

        field.clear()
        field.send_keys(name)

    def click_search(self):

        self.wait.until(
            EC.element_to_be_clickable(self.search_button)
        ).click()

    def verify_merchant(self, merchant_id):

        try:

            row = (
                By.XPATH,
                f"//table/tbody/tr[td[normalize-space()='{merchant_id}']]"
            )

            merchant = self.wait.until(
                EC.visibility_of_element_located(row)
            )

            return merchant.text

        except Exception:

            return "Fail"

    def click_clear(self):

        self.wait.until(
            EC.element_to_be_clickable(self.clear_button)
        ).click()

    # ==========================================
    # UPDATE MERCHANT STATUS METHODS
    # ==========================================

    def click_update_merchant_status(self):

        self.wait.until(
            EC.element_to_be_clickable(self.update_status_button)
        ).click()

        self.wait.until(
            EC.visibility_of_element_located(self.status_dialog)
        )

    def enter_merchant_id(self, mid):

        dialog = self.wait.until(
            EC.visibility_of_element_located(self.status_dialog)
        )

        field = dialog.find_element(*self.merchant_id)

        field.clear()
        field.send_keys(str(mid))

    def select_merchant_status(self, status):

        dialog = self.wait.until(
            EC.visibility_of_element_located(self.status_dialog)
        )

        dropdown = dialog.find_element(*self.status_dropdown)

        Select(dropdown).select_by_value(status)

    def click_status_submit(self):

        dialog = self.wait.until(
            EC.visibility_of_element_located(self.status_dialog)
        )

        dialog.find_element(*self.submit_button).click()

    def get_status_response(self):

        dialog = self.wait.until(
            EC.visibility_of_element_located(self.status_dialog)
        )

        def get_feedback(driver):

            feedback = dialog.find_element(
                *self.status_message
            ).text.strip()

            if feedback and "Processing request" not in feedback:

                return feedback

            return False

        return self.wait.until(get_feedback)

    def close_status_dialog(self):

        dialog = self.wait.until(
            EC.visibility_of_element_located(self.status_dialog)
        )

        dialog.find_element(*self.close_button).click()

        self.wait.until(
            EC.invisibility_of_element_located(self.status_dialog)
        )

        print("Status Dialog Closed")
