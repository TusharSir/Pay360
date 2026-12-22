from selenium.webdriver.common.by import By

class create_refund:
    create_refund_button_xpath = '//*[@id="content"]/section/div[1]/button'
    payment_id_field_xpath = '/html/body/dialog/section/form/div/label[1]/input'
    refund_amount_xpath = '/html/body/dialog/section/form/div/label[2]/input'
    submit_button_xpath = '/html/body/dialog/section/form/button'
    display_message_xpath= '/html/body/dialog/section/form/p'


    def __init__(self,driver):
        self.driver=driver

    def click_create_refund(self):
        self.driver.find_element(By.XPATH,self.create_refund_button_xpath).click()

    def enter_payment_id(self,payment_id):
        self.driver.find_element(By.XPATH,self.payment_id_field_xpath).send_keys(payment_id)

    def enter_refund_amount(self,amount):
        self.driver.find_element(By.XPATH,self.refund_amount_xpath).send_keys(amount)

    def click_submit_button(self):
        self.driver.find_element(By.XPATH,self.submit_button_xpath).click()

    def submit_message(self):
        self.driver.find_element(By.XPATH,self.display_message_xpath).text