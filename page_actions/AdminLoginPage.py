from selenium.webdriver.common.by import By


class AdminLoginPage:
    text_username_id = "Email"
    text_password_id =  "Password"
    btn_login_xpath = "//button[@class='button-1 login-button']"
    link_logout="Logout"

    def __init__(self, driver):
        self.driver = driver

    def login(self,username,password):
        self.driver.find_element(By.ID,self.text_username_id).clear()
        self.driver.find_element(By.ID, self.text_username_id).send_keys(username)
        self.driver.find_element(By.ID, self.text_password_id).clear()
        self.driver.find_element(By.ID,self.text_password_id).send_keys(password)
        self.driver.find_element(By.XPATH,self.btn_login_xpath).click()

    def loggout(self):
        self.driver.find_element(By.LINK_TEXT,self.link_logout).click()








