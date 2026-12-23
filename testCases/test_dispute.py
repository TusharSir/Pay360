import time

import allure
import pytest


from Utilities.Logger import log_generator_class  # user define class import
from pageObjects.Login_Page import Login_Page_Class # user define class import
from pageObjects.Disputes_Chargebacks import Disputes_chargebacks_Class
from pageObjects.Disputes_Chargebacks import Dispute_Grid
from Utilities.Read_Config import ReadConfigClass  # user define class import

@pytest.mark.usefixtures("browser_setup") # new

class Test_dispute_Chargebacks:
    driver = None  # new
    username = ReadConfigClass.get_data_for_email()
    password = ReadConfigClass.get_data_for_password()
    login_url = ReadConfigClass.get_login_url()
    log = log_generator_class.loggen_method()

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Verify Disputes and discharge link")
    @allure.description("This test case is to validate Disputes and discharge link functionality ")
    @allure.link("login_url")
    @allure.story("Story 1")
    @allure.epic("Epic 1")
    @allure.tag("smoke", "regression", "login")
    @pytest.mark.smoke
    @pytest.mark.regression
    def test_TC_Disputes_001(self):
        self.log.info("test_TC_Disputes_001 is Started")
        self.log.info("Openning Browser")
        self.driver.get(self.login_url)
        self.log.info(f"Go to this Url--> {self.login_url}")
        self.lp = Login_Page_Class(self.driver)
        self.lp.enter_username(self.username)
        self.log.info(f"Entering UserName--> {self.username}")
        self.lp.enter_password(self.password)
        self.log.info(f"Entering Password--> {self.password}")
        self.lp.click_sign_in()
        self.log.info("Click Login Button")
        self.dc=Disputes_chargebacks_Class(self.driver)
        self.dc.click_link_dispute_chargebacks()
        self.log.info("Click on Disputes Chargebacks link")
        if self.dc.dispute_header() == "Pass":
            self.log.info("check header Disputes and Chargebacks Page")
            self.driver.save_screenshot("Screenshots\\test_TC_Disputes_001_passed.png")
            allure.attach(self.driver.get_screenshot_as_png(),
                          name="test_TC_Disputes_001_passed",
                          attachment_type=allure.attachment_type.PNG)
            self.log.info("test_TC_Disputes_001 is passed")
            assert True
        else:
            self.driver.save_screenshot("Screenshots\\test_TC_Disputes_001_failed.png")
            allure.attach(self.driver.get_screenshot_as_png(),
                          name="test_TC_Disputes_001_failed",
                          attachment_type=allure.attachment_type.PNG)
            self.log.info("test_TC_Disputes_001 is Failed")
            assert False
        self.log.info("test_TC_Disputes_001 is Completed")

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Verify dispute and discharge search functionality")
    @allure.description("This test case is to validate dispute and discharge search functionality ")
    @allure.link("login_url")
    @allure.story("Story 1")
    @allure.epic("Epic 1")
    @allure.tag("smoke", "regression", "login")
    @pytest.mark.smoke
    @pytest.mark.regression
    @pytest.mark.skip
    def test_TC_Disputes_004(self):
        self.log.info("test_TC_Disputes_004 is Started")
        self.log.info("Openning Browser")
        self.driver.get(self.login_url)
        self.log.info(f"Go to this Url--> {self.login_url}")
        self.lp = Login_Page_Class(self.driver)
        self.lp.enter_username(self.username)
        self.log.info(f"Entering UserName--> {self.username}")
        self.lp.enter_password(self.password)
        self.log.info(f"Entering Password--> {self.password}")
        self.lp.click_sign_in()
        self.log.info("Click Login Button")
        self.dc = Disputes_chargebacks_Class(self.driver)
        self.dc.click_link_dispute_chargebacks()
        self.log.info("Click on Disputes Chargebacks link")
        self.dc.enter_search_records("Incorrect billed amount")
        self.log.info("Entering Payment ID")
        self.dc.click_search()
        self.log.info("Clicked on Search button")
        self.tb_dc=Dispute_Grid(self.driver)
        if self.tb_dc.validate_search_record("Incorrect billed amount") == True:
            self.log.info("checking record")
            self.driver.save_screenshot(
                "Screenshots\\test_TC_Disputes_004_passed.png")
            allure.attach(self.driver.get_screenshot_as_png(),
                          name="test_TC_Disputes_004_passed",
                          attachment_type=allure.attachment_type.PNG)
            self.log.info("test_TC_Disputes_004 is passed")
            assert True
        else:
            self.driver.save_screenshot(
                "Screenshots\\test_TC_Disputes_004_failed.png")
            allure.attach(self.driver.get_screenshot_as_png(),
                          name="test_TC_Disputes_004_failed",
                          attachment_type=allure.attachment_type.PNG)
            self.log.info("test_TC_Disputes_004 is failed")
            assert False
        self.dc.click_clear()
        self.log.info("click on clear search")
        self.dc.click_sign_out()
        self.log.info("click on sign out")
        self.log.info("test_TC_Disputes_004 is Completed")






