
import configparser
import uuid
from pathlib import Path

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

from pageObjects.Login_Page import Login_Page_Class


# --------------------------------------------------
# PROJECT CONFIGURATION
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]

TEAM_CONFIG = PROJECT_ROOT / "Configurations" / "config.ini"

PAYMENT_CONFIG_PATH = (
    PROJECT_ROOT / "Configurations" / "payment_config.ini"
)


def save_generated_payment_id(key, payment_id):
    """Save a generated payment ID in payment_config.ini."""
    parser = configparser.ConfigParser()

    if PAYMENT_CONFIG_PATH.exists():
        parser.read(str(PAYMENT_CONFIG_PATH), encoding="utf-8")

    if not parser.has_section("generated_payments"):
        parser.add_section("generated_payments")

    parser.set("generated_payments", key, str(payment_id))

    with open(PAYMENT_CONFIG_PATH, "w", encoding="utf-8") as config_file:
        parser.write(config_file)

    print("Saved {} = {}".format(key, payment_id))


def get_generated_payment_id(key):
    """Read a generated payment ID from payment_config.ini."""
    parser = configparser.ConfigParser()

    loaded = parser.read(str(PAYMENT_CONFIG_PATH), encoding="utf-8")
    if not loaded:
        raise FileNotFoundError(
            "Payment config not found: " + str(PAYMENT_CONFIG_PATH)
        )

    payment_id = parser.get(
        "generated_payments",
        key,
        fallback=""
    ).strip()

    if not payment_id:
        raise ValueError(
            "Payment ID not found for '{}' in payment_config.ini".format(key)
        )

    return payment_id


def _team_login_url():
    parser = configparser.RawConfigParser()

    loaded = parser.read(str(TEAM_CONFIG), encoding="utf-8")

    if not loaded:
        raise FileNotFoundError(
            "Team config not found: " + str(TEAM_CONFIG)
        )

    return parser.get("app urls", "login_url")


def _payment_config():
    parser = configparser.ConfigParser()

    loaded = parser.read(
        str(PAYMENT_CONFIG_PATH),
        encoding="utf-8"
    )

    if not loaded:
        raise FileNotFoundError(
            "Payment config not found: " + str(PAYMENT_CONFIG_PATH)
        )

    required_sections = ["admin", "payment"]

    for section in required_sections:
        if not parser.has_section(section):
            raise ValueError(
                "Missing section in payment_config.ini: " + section
            )

    return parser


PAYMENT_CONFIG = _payment_config()

ADMIN_USERNAME = PAYMENT_CONFIG.get("admin", "username")
ADMIN_PASSWORD = PAYMENT_CONFIG.get("admin", "password")


def _payment_data():

    data = {
        "customer_id": PAYMENT_CONFIG.get(
            "payment", "customer_id"
        ),

        "merchant_id": PAYMENT_CONFIG.get(
            "payment", "merchant_id"
        ),

        "card_id": PAYMENT_CONFIG.get(
            "payment", "card_id", fallback=""
        ),

        "method": PAYMENT_CONFIG.get(
            "payment", "method", fallback="CREDIT_CARD"
        ),

        "currency": PAYMENT_CONFIG.get(
            "payment", "currency", fallback="INR"
        ),

        "amount": PAYMENT_CONFIG.get(
            "payment", "amount", fallback="100"
        ),

        "scenario": PAYMENT_CONFIG.get(
            "payment", "scenario", fallback="APPROVE"
        )
    }

    if (
        data["method"] in ("CREDIT_CARD", "DEBIT_CARD")
        and not data["card_id"]
    ):
        raise ValueError(
            "card_id is required for CREDIT_CARD or DEBIT_CARD payments."
        )

    return data


# --------------------------------------------------
# PAYMENT PAGE ACTIONS
# --------------------------------------------------

class PaymentModulePage:
    """Payment UI actions kept local to this new test script."""

    PAYMENTS_MENU = (
        By.CSS_SELECTOR,
        "button[data-module='payments']"
    )

    AUTHORIZE_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Authorize payment']"
    )

    CAPTURE_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Capture authorized payment']"
    )

    REVERSE_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Reverse authorized payment']"
    )

    def __init__(self, driver):

        self.driver = driver

        self.wait = WebDriverWait(driver, 20)

    def _enter(self, locator, value):

        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )

        element.clear()

        element.send_keys(str(value))

    def _select(self, locator, value):

        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )

        Select(element).select_by_value(value)

    def _open_payments(self):

        menu = self.wait.until(
            EC.visibility_of_element_located(
                self.PAYMENTS_MENU
            )
        )

        if menu.get_attribute("aria-current") != "page":

            self.wait.until(
                EC.element_to_be_clickable(
                    self.PAYMENTS_MENU
                )
            ).click()

    def _final_feedback(self, locator):

        wait = WebDriverWait(self.driver, 45)

        return wait.until(
            lambda driver: (
                text if (
                    (text := driver.find_element(*locator).text.strip())
                    and "processing request" not in text.lower()
                ) else False
            )
        )

    def _close_dialog(self, name):

        dialog = (
            By.CSS_SELECTOR,
            "dialog.record-dialog[aria-label='"
            + name + "'][open]"
        )

        close_button = (
            By.CSS_SELECTOR,
            "dialog.record-dialog[aria-label='"
            + name + "'][open] "
            ".record-dialog-head button"
        )

        self.wait.until(
            EC.element_to_be_clickable(close_button)
        ).click()

        self.wait.until(
            EC.invisibility_of_element_located(dialog)
        )

    @staticmethod
    def extract_payment_id(response):

        import re

        match = re.search(
            r"\bID:\s*(\d+)",
            response
        )

        if not match:
            raise AssertionError(
                "Payment ID not found in response: " + response
            )

        return match.group(1)

    # --------------------------------------------------
    # AUTHORIZE PAYMENT
    # --------------------------------------------------

    def authorize(self, data):

        self._open_payments()

        self.wait.until(
            EC.element_to_be_clickable(
                self.AUTHORIZE_BUTTON
            )
        ).click()

        dialog = (
            By.CSS_SELECTOR,
            "dialog.record-dialog[aria-label='Authorize payment'][open]"
        )

        self.wait.until(
            EC.visibility_of_element_located(dialog)
        )

        self._enter(
            (By.NAME, "request_key"),
            "qa-pay-" + uuid.uuid4().hex[:12]
        )

        self._enter(
            (By.NAME, "customer_id"),
            data["customer_id"]
        )

        self._enter(
            (By.NAME, "merchant_id"),
            data["merchant_id"]
        )

        self._select(
            (By.NAME, "method"),
            data["method"]
        )

        self._select(
            (By.NAME, "currency"),
            data["currency"]
        )

        self._enter(
            (By.NAME, "amount"),
            data["amount"]
        )

        if data["method"] in ("CREDIT_CARD", "DEBIT_CARD"):

            self._enter(
                (By.NAME, "card_id"),
                data["card_id"]
            )

        self._select(
            (By.NAME, "scenario"),
            data["scenario"]
        )

        submit = (
            By.CSS_SELECTOR,
            "dialog[aria-label='Authorize payment'][open] "
            "form button[type='submit']"
        )

        self.wait.until(
            EC.element_to_be_clickable(submit)
        ).click()

        feedback = (
            By.CSS_SELECTOR,
            "dialog[aria-label='Authorize payment'] "
            ".inline-feedback"
        )

        result = self._final_feedback(feedback)

        self._close_dialog("Authorize payment")

        return result

    # --------------------------------------------------
    # CAPTURE / REVERSE PAYMENT
    # --------------------------------------------------

    def _payment_action(self, payment_id, action):

        if action == "capture":

            button = self.CAPTURE_BUTTON

            dialog_name = "Capture authorized payment"

        else:

            button = self.REVERSE_BUTTON

            dialog_name = "Reverse authorized payment"

        self._open_payments()

        self.wait.until(
            EC.element_to_be_clickable(button)
        ).click()

        dialog = (
            By.CSS_SELECTOR,
            "dialog.record-dialog[aria-label='"
            + dialog_name + "'][open]"
        )

        self.wait.until(
            EC.visibility_of_element_located(dialog)
        )

        payment_input = (
            By.CSS_SELECTOR,
            "dialog[aria-label='"
            + dialog_name + "'] input[name='id']"
        )

        self._enter(
            payment_input,
            payment_id
        )

        submit = (
            By.CSS_SELECTOR,
            "dialog[aria-label='"
            + dialog_name + "'][open] "
            "form button[type='submit']"
        )

        self.wait.until(
            EC.element_to_be_clickable(submit)
        ).click()

        feedback = (
            By.CSS_SELECTOR,
            "dialog[aria-label='"
            + dialog_name + "'] .inline-feedback"
        )

        result = self._final_feedback(feedback)

        self._close_dialog(dialog_name)

        return result

    def capture(self, payment_id):

        return self._payment_action(
            payment_id,
            "capture"
        )

    def reverse(self, payment_id):

        return self._payment_action(
            payment_id,
            "reverse"
        )


# --------------------------------------------------
# PAYMENT TEST CASES
# --------------------------------------------------

@pytest.mark.payments
@pytest.mark.usefixtures("browser_setup")
class TestPaymentModule:

    driver = None

    def setup_method(self):

        self.driver.get(_team_login_url())

        username = ADMIN_USERNAME

        password = ADMIN_PASSWORD

        # Reuse existing team login page object.
        # No changes to Login_Page.py are required.

        login = Login_Page_Class(self.driver)

        login.enter_username(username)

        login.enter_password(password)

        login.click_sign_in()

        WebDriverWait(self.driver, 20).until(
            lambda d: (
                d.find_element(By.ID, "app-view")
                if d.find_elements(By.ID, "app-view")
                and d.find_element(By.ID, "app-view").is_displayed()
                else (
                    d.find_element(By.ID, "page-title")
                    if d.find_elements(By.ID, "page-title")
                    and d.find_element(By.ID, "page-title").is_displayed()
                    else False
                )
            )
        )

    def teardown_method(self):

        # Sign out between payment tests.

        logout = self.driver.find_elements(
            By.XPATH,
            "//button[@id='logout']"
        )

        if logout:

            logout[0].click()

    # --------------------------------------------------
    # TEST 1: AUTHORIZE PAYMENT
    # --------------------------------------------------
    @pytest.mark.skip
    def test_authorize_valid_payment(self):

        result = PaymentModulePage(
            self.driver
        ).authorize(_payment_data())

        assert "Authorize payment completed" in result, result

        assert "AUTHORIZED" in result.upper(), result

        payment_id = PaymentModulePage.extract_payment_id(
            result
        )

        print("Authorized payment ID:", payment_id)

    # --------------------------------------------------
    # CREATE FRESH AUTHORIZED PAYMENT
    # --------------------------------------------------

    def _create_fresh_authorized_payment(self):

        data = _payment_data()

        data["scenario"] = "APPROVE"

        result = PaymentModulePage(
            self.driver
        ).authorize(data)

        assert "Authorize payment completed" in result, result

        assert "AUTHORIZED" in result.upper(), result

        return PaymentModulePage.extract_payment_id(
            result
        )

    # --------------------------------------------------
    # TEST 2: CAPTURE PAYMENT
    # --------------------------------------------------
    @pytest.mark.skip
    def test_capture_authorized_payment(self):

        page = PaymentModulePage(self.driver)

        payment_id = self._create_fresh_authorized_payment()

        save_generated_payment_id("capture_payment_id", payment_id)
        capture_id = get_generated_payment_id("capture_payment_id")

        result = page.capture(capture_id)

        assert "CAPTURED" in result.upper(), result
        print("Captured payment ID:", capture_id)

    # --------------------------------------------------
    # TEST 3: REVERSE PAYMENT
    # --------------------------------------------------
    @pytest.mark.skip
    def test_reverse_authorized_payment(self):

        page = PaymentModulePage(self.driver)

        payment_id = self._create_fresh_authorized_payment()

        save_generated_payment_id("reverse_payment_id", payment_id)
        reverse_id = get_generated_payment_id("reverse_payment_id")

        result = page.reverse(reverse_id)

        assert "REVERSED" in result.upper(), result
        print("Reversed payment ID:", reverse_id)
