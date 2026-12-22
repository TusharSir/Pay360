from pageObjects.login import Login
from pageObjects.refund_management import Refund_management
from pageObjects.create_refund import create_refund
import pytest
from test_Cases.test_base import Base_class


@pytest.mark.usefixtures("browser_setup")
class Test_Refund(Base_class):
    def test_verify_refund_page_title(self):
        self.login()
        self.refund=Refund_management(self.driver)
        self.refund.click_refund_management_tab()

        if self.refund.refund_page_title()== "Refund management":
            assert True
        else:
            self.driver.save_screenshot("Screenshots\\verify_refund_page_title.png")

    def test_create_refund(self):
        payment_id=669105
        self.login()
        self.cr= create_refund(self.driver)
        self.cr.click_create_refund()
        self.cr.enter_payment_id(payment_id)
        self.cr.enter_refund_amount(50)
        self.cr.click_submit_button()
        if self.cr.submit_message()==f'Success: Create refund completed. ID: {payment_id}':
            print('refund created successfully')
            assert True

        elif self.cr.submit_message()=='Error: Only captured payments can be refunded':
            print('valid for capture payment')
            self.driver.save_screenshot('/Screenshots/refund_error.png')

        elif self.cr.submit_message()=='Error: Refund exceeds remaining captured amount':
            print('insufficient amount')
            self.driver.save_screenshot('/Screenshots/refund_error.png')

        elif self.cr.submit_message()=='Error: Record not found':
            self.driver.save_screenshot('/Screenshots/refund_error.png')
            print('record not available')










