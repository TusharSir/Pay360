from selenium.webdriver.common.by import By

class Refund_management:

    refund_management_tab_xpath='//*[@id="menu"]/button[6]'
    page_title_id= "page-title"


    def __init__(self,driver):
        self.driver=driver

    def click_refund_management_tab(self):
        self.driver.find_element(By.XPATH,self.refund_management_tab_xpath).click()

    def refund_page_title(self):
        self.driver.find_element(By.ID,self.page_title_id).text


