from selenium.webdriver.common.by import By

class SigninPage():
    # Variable Name Format: TypeofElement_WhatKindOfElement_WhichLocator="Name"
    txt_email_xpath = "//input[@id=':Rb7rqtdb:-form-item']"
    txt_password_xpath = "//input[@placeholder='Enter your password']"
    btn_signin_xpath = "//button[normalize-space()='Sign in']"

    #2)Write a Constructor
    def __init__(self, driver):
        self.driver = driver

    #3)Write Action Methods
    def setemail(self,email):
        self.driver.find_element(By.XPATH, self.txt_email_xpath).send_keys(email)
    def setpassword(self,password):
        self.driver.find_element(By.XPATH, self.txt_password_xpath).send_keys(password)
    def cickSignin(self):
        self.driver.find_element(By.XPATH, self.btn_signin_xpath).click()
