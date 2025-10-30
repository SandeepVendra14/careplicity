from selenium.webdriver.common.by import By

class Dashboard():
    # Variable Name Format: TypeofElement_WhatKindOfElement_WhichLocator="Name"
    btn_viewall_xpath = "//span[normalize-space()='View All']"

    #2)Write a Constructor
    def __init__(self, driver):
        self.driver = driver

    #3)Write Action Methods

    def cickViewall(self):
        self.driver.find_element(By.XPATH, self.btn_viewall_xpath).click()

