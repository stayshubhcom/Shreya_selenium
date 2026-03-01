import pytest
from selenium.webdriver.common.by import By

from page_actions.AdminLoginPage import AdminLoginPage
from utilities.ReadProperties import ReadConfig
from utilities.custom_logger import LogMaker
from utilities import Excel_Sheet
import time

class TestAdminLoginDataDriven:

    admin_page_url= ReadConfig.get_admin_page_url()
    logger_ = LogMaker.log_generate()
    path="./test_data/AdminData.xlsx"
    status_list=[]

    def test_valid_admin_login_data_driven(self,setup):
        self.logger_.info("Execution started test_valid_admin_login_data_driven started")
        self.driver = setup
        self.driver.implicitly_wait(10)

        self.adminLoginObj = AdminLoginPage(self.driver)
        self.rows=Excel_Sheet.get_row_count(self.path,"Sheet1")

        for r in range(2,self.rows+1):
            self.driver.get(self.admin_page_url)
            self.username=Excel_Sheet.read_data(self.path,"Sheet1",r,1)
            self.password = Excel_Sheet.read_data(self.path, "Sheet1", r, 2)
            self.exp_login = Excel_Sheet.read_data(self.path, "Sheet1", r, 3)
            self.adminLoginObj.login(self.username, self.password)
            time.sleep(5)
            act_title=self.driver.title
            exp_title="Dashboard / nopCommerce administration"
            if act_title == exp_title:
                if self.exp_login == "Yes":
                    self.logger_.info("Test case passed")
                    self.status_list.append("Pass")
                    self.adminLoginObj.loggout()
                elif self.exp_login == "No":
                    self.logger_.info("Test case Failed")
                    self.status_list.append("Fail")
                    self.adminLoginObj.loggout()

            elif act_title != exp_title:
                if self.exp_login=="Yes":
                    self.logger_.info("Test case Failed")
                    self.status_list.append("Fail")
                elif self.exp_login=="No":
                    self.logger_.info("Test case passed")
                    self.status_list.append("Pass")
        print("Status list is",self.status_list)

        if "Fail" in self.status_list:
            self.logger_ .info("Test admin data driven is failed")
            assert False
        else:
            self.logger_.info("Test admin data driven is passed")
            assert True










