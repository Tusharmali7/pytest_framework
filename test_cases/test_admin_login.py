import allure
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from base_pages.Login_Admin_Page import Login_Admin_Page
from utilities.read_propertise import  Read_Config
from utilities.custom_logger import Log_Maker

@allure.epic("NOPCommerce")
@allure.suite("Functional Test")
@allure.feature("Login Test")
@allure.feature("Login Test")
@allure.story("Login Page Test")
class Test_01_Admin_Login:
        admin_url = Read_Config.read_admin_url()
        username = Read_Config.read_username()
        password = Read_Config.read_password()
        invalid_username = Read_Config.read_invalid_username()
        logger = Log_Maker.log_gen()

        @allure.title("Login title Test")
        @allure.severity(allure.severity_level.BLOCKER)
        def test_title_verification(self):
            self.logger.info("**************Test_01_Admin_Login***************")
            self.logger.info("**************Title_verification***************")
            self.driver = webdriver.Chrome()
            self.driver.maximize_window()
            self.driver.get(self.admin_url)
            act_title = self.driver.title
            exp_title = "nopCommerce demo store. Login"

            if exp_title == act_title:
                self.logger.info("**************Title_verification_Successfully***************")
                assert True
                self.driver.close()
            else:
                self.driver.save_screenshot(".\\screenshots\\test_title_verification_fail.png")
                self.driver.close()
                assert False

        @allure.title("Login valid Test")
        def test_valid_login(self):
            self.logger.info("**************Test_valid_login_Started***************")
            self.driver = webdriver.Chrome()
            self.driver.maximize_window()
            self.driver.get(self.admin_url)
            self.driver.implicitly_wait(30)
            self.admin_lp = Login_Admin_Page(self.driver)
            self.admin_lp.enter_username(self.username)
            self.admin_lp.enter_password(self.password)
            self.admin_lp.click_login()

            act_dashboard_text = self.driver.find_element(By.XPATH, "//div[@class='content-header']/h1").text

            if act_dashboard_text == "Dashboard":
                self.logger.info("**************Test_valid_login_Successfully***************")
                assert True
                self.driver.close()
            else:
                self.logger.info("**************Test_valid_login_Failed***************")
                self.driver.save_screenshot(".\\screenshots\\test_valid_login_fail.png")
                self.driver.close()
                assert False

        @allure.title("Login invalid Test")
        def test_invalid_login(self):
            self.logger.info("**************Test_Invalid_login_Started***************")
            self.driver = webdriver.Chrome()
            self.driver.maximize_window()
            self.driver.get(self.admin_url)
            self.admin_lp = Login_Admin_Page(self.driver)
            self.admin_lp.enter_username(self.invalid_username)
            self.admin_lp.enter_password(self.password)
            self.admin_lp.click_login()
            act_dashboard_err_msg = self.driver.find_element(By.XPATH, "//div[@class='message-error validation-summary-errors']/ul/li").text

            if act_dashboard_err_msg == "No customer account found":
                self.logger.info("**************Test_Invalid_login_Successfully***************")
                assert True
                self.driver.close()
            else:
                self.logger.info("**************Test_Invalid_login_Failed***************")
                self.driver.save_screenshot(".\\screenshots\\test_Invalid_login_fail.png")
                self.driver.close()
                assert False
