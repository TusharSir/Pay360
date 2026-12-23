import time

from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support.select import Select

class Disputes_chargebacks_Class:
    link_dispute_chargebacks = "//button[@data-module='disputes']"
    text_search_records = "//input[@placeholder='Search records']"
    button_search = "//button[normalize-space()='Search']"
    button_clear = "//button[normalize-space()='Clear']"
    h_dispute_chargebacks = "//h1[@id='page-title']"
    button_sign_out = "//button[@id='logout']"

    def __init__(self,driver):
        self.driver = driver

    def click_link_dispute_chargebacks(self):
        self.driver.find_element(By.XPATH,self.link_dispute_chargebacks).click()

    def enter_search_records(self,search_records):
        self.driver.find_element(By.XPATH,self.text_search_records).send_keys(search_records)

    def click_search(self):
        self.driver.find_element(By.XPATH,self.button_search).click()

    def click_clear(self):
        self.driver.find_element(By.XPATH,self.button_clear).click()

    def click_sign_out(self):
        self.driver.find_element(By.XPATH,self.button_sign_out).click()

    def dispute_header(self):
        try:
            # Wait to load menu button
            WebDriverWait(self.driver, 5).until(expected_conditions.visibility_of_element_located((By.XPATH, self.h_dispute_chargebacks)))
            return "Pass"
        except:
            return "Fail"




#Open dispute menu
class Open_dispute_Class:
    button_open_dispute = "//button[normalize-space()='Open dispute']"
    text_payment_id_open_dispute = "//input[@name='payment_id']"
    text_reason_open_dispute = "//input[@name='reason']"
    button_submit_open_dispute = "//button[contains(normalize-space(),'Submit')]"
    button_close_open_dispute = "//button[contains(text(),'Close')]"

    def __init__(self,driver):
        self.driver = driver

    def click_open_dispute(self):
        self.driver.find_element(By.XPATH,self.button_open_dispute).click()

    def enter_payment_id(self,payment_id):
        self.driver.find_element(By.XPATH,self.text_payment_id_open_dispute).send_keys(payment_id)

    def enter_reason(self,reason):
        self.driver.find_element(By.XPATH,self.text_reason_open_dispute).send_keys(reason)

    def click_submit_dispute(self):
        self.driver.find_element(By.XPATH,self.button_submit_open_dispute).click()

    def click_close_dispute(self):
        self.driver.find_element(By.XPATH,self.button_close_open_dispute).click()


#Resolve_dispute
class Resolve_Dispute_Class:
    button_resolve_dispute = "//button[normalize-space()='Resolve dispute']"
    text_dispute_id_resolve_dispute = "//input[@name='id']"
    dropdown_decision_resolve_dispute = "//select[@name='status']"
    button_submit_resolve_dispute = "//button[normalize-space()='Submit']"
    button_close_resolve_dispute = "//button[contains(normalize-space(),'Close')]"

    def __init__(self,driver):
        self.driver = driver

    def click_resolve_dispute(self):
        self.driver.find_element(By.XPATH,self.button_resolve_dispute).click()

    def enter_dispute_id(self,dispute_id):
        self.driver.find_element(By.XPATH,self.text_dispute_id_resolve_dispute).send_keys(dispute_id)

    def select_decision(self,decision):
        dropdown = Select(
        self.driver.find_element(By.XPATH,self.dropdown_decision_resolve_dispute)
        )
        dropdown.select_by_visible_text(decision)

    def click_submit_resolve_dispute(self):
        self.driver.find_element(By.XPATH,self.button_close_resolve_dispute).click()

    def click_close_resolve_dispute(self):
        self.driver.find_element(By.XPATH,self.button_close_resolve_dispute).click()

#Dispute_Grid
class Dispute_Grid:
    table_values = "//table//tbody//td"

    def __init__(self,driver):
        self.driver = driver

    def validate_search_record(self, value):
        cell_xpath = f"//table//tbody//td[normalize-space()='{value}']"
        try:
            WebDriverWait(self.driver, 10).until(
                expected_conditions.visibility_of_element_located((By.XPATH, cell_xpath))
            )
            return True
        except TimeoutException:
            return False



