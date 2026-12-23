
import pytest

from pageObjects.Merchant_Page import Merchant_Page_Class


@pytest.mark.usefixtures("browser_setup")
class Test_Merchant:

    driver = None

    # ==========================================
    # ADMIN LOGIN CREDENTIALS
    # ==========================================

    username = "akash12345"
    password = "Akash@123456"

    # ==========================================
    # EXISTING MERCHANT DETAILS
    # ==========================================

    merchant_name = "Pay360 Automation 1797926762"
    merchant_id = "669147"

    # ==========================================
    # SETUP METHOD
    # ==========================================

    def setup_method(self):

        self.merchant_page = Merchant_Page_Class(self.driver)

        # Open Application if required
        if not self.driver.current_url.startswith(
                "https://apps.credence.in/digital-payments/"
        ):
            self.merchant_page.open_application()

        # Admin Login
        if not self.merchant_page.is_logged_in():

            self.merchant_page.enter_username(self.username)
            self.merchant_page.enter_password(self.password)
            self.merchant_page.click_login()

            assert self.merchant_page.verify_login() == "Pass"

            print("Admin Login Successful")

        else:

            print("Admin Already Logged In")

        # Verify Merchant Page
        if self.merchant_page.verify_merchant_page() != "Pass":
            self.merchant_page.click_merchant_menu()

            assert self.merchant_page.verify_merchant_page() == "Pass", (
                "Unable to open Merchant Management Page"
            )

        print("Merchant Management Page Opened")

    # ==========================================
    # TEST CASE 1: SEARCH MERCHANT
    # ==========================================

    def test_search_merchant(self):

        self.merchant_page.enter_merchant_name(
            self.merchant_name
        )

        self.merchant_page.click_search()

        merchant_record = self.merchant_page.verify_merchant(
            self.merchant_id
        )

        assert merchant_record != "Fail", (
            f"Merchant ID {self.merchant_id} not found"
        )

        assert self.merchant_name in merchant_record, (
            f"Merchant name not matching: {merchant_record}"
        )

        print("Merchant Search Test: PASS")

        print("Merchant Record:", merchant_record)

        self.merchant_page.click_clear()

        print("Clear Search Test: PASS")

    # ==========================================
    # TEST CASE 2: UPDATE MERCHANT STATUS
    # ==========================================

    @pytest.mark.parametrize(
        "status",
        ["INACTIVE", "ACTIVE"]
    )
    def test_update_merchant_status(self, status):

        # Open Update Status Form
        self.merchant_page.click_update_merchant_status()

        # Enter Merchant ID
        self.merchant_page.enter_merchant_id(
            self.merchant_id
        )

        # Select Merchant Status
        self.merchant_page.select_merchant_status(status)

        # Submit Status
        self.merchant_page.click_status_submit()

        # Get Application Response
        response = self.merchant_page.get_status_response()

        print("Merchant ID:", self.merchant_id)

        print("Selected Status:", status)

        print("Application Response:", response)

        # Verify Response
        assert "success" in response.lower(), (
            f"Merchant status update failed: {response}"
        )

        print(f"Update Merchant Status {status}: PASS")

        # Close Status Dialog
        self.merchant_page.close_status_dialog()
