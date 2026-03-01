import pytest
from selenium.webdriver.common.by import By

from page_actions.AdminLoginPage import AdminLoginPage
from utilities.ReadProperties import ReadConfig
from utilities.custom_logger import LogMaker

class TestAdminLogin:

    admin_page_url= ReadConfig.get_admin_page_url()
    username=ReadConfig.get_username()
    password=ReadConfig.get_password()
    invalid_username=ReadConfig.get_invalid_username()
    logger_ = LogMaker.log_generate()

    @pytest.mark.regression
    def test_title_verification(self,setup):
        self.logger_.info("Execution started test_title_verification")
        self.driver = setup
        self.driver.get(self.admin_page_url)
        act_title=self.driver.title
        exp_title="nopCommerce demo store. Login"
        if act_title == exp_title:
            assert True
            self.driver.close()
        else:
            self.driver.close()

            assert False

    @pytest.mark.sanity
    def test_valid_admin_login(self,setup):
        self.logger_.info("Execution started test_valid_admin_login")
        self.driver = setup
        self.driver.get(self.admin_page_url)
        self.adminLoginObj = AdminLoginPage(self.driver)
        self.adminLoginObj.login(self.username,self.password)
        act_dashboard_text= self.driver.find_element(By.XPATH,"//h1[contains(text(),'Dashboard')]").text
        if act_dashboard_text == "Dashboard":
            assert True
            self.driver.close()
        else:
            self.logger_.error("************Error**********")
            self.driver.save_screenshot("./screenshots/test_valid_admin_login.png")
            self.driver.close()
            assert False

    @pytest.mark.regression
    @pytest.mark.sanity
    def test_invalid_admin_login(self,setup):
        self.logger_.info("Execution started test_invalid_admin_login")
        self.driver = setup
        self.driver.get(self.admin_page_url)
        self.adminLoginObj = AdminLoginPage(self.driver)
        self.adminLoginObj.login(self.invalid_username,self.password)
        act_dashboard_text= self.driver.find_element(By.XPATH,"//div[@class='message-error validation-summary-errors']/ul/li").text
        if act_dashboard_text == "No customer account found":
            assert True
            self.driver.close()
        else:
            self.driver.close()
            assert False





