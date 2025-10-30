import time
from selenium.webdriver.support.wait import WebDriverWait
from pageObjects.SigninPage import SigninPage
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

class Test_001_Signin:
    baseURL = "https://dev--careplicity.netlify.app/sign-in"

    def test_account_reg(self,setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        time.sleep(3)
        self.driver.maximize_window()

        self.sp = SigninPage(self.driver)
        self.sp.setemail("sandeepvendra2023@gmail.com")
        time.sleep(3)
        self.sp.setpassword("Test@123")
        time.sleep(3)
        self.sp.cickSignin()
        time.sleep(10)

        print("Test Case 1: Login Successful")

        screenshot_path = "./Screenshots/login_success.png"
        self.driver.save_screenshot(screenshot_path)
        print(f" Screenshot saved at: {screenshot_path}")

        self.driver.find_element(By.XPATH, "//span[normalize-space()='View All']").click()
        time.sleep(10)

        # Fetching the header text on the next page
        section_header = self.driver.find_element(By.XPATH, "//span[normalize-space(text())='Health Snapshot']").text
        print("Section Header:", section_header)

        # Comparing with expected value
        expected_header = "Health Snapshot"
        assert section_header == expected_header, f"Expected '{expected_header}', got '{section_header}'"
        print(f"Test Case 2: View all button on dashboard successfully redirected to : {expected_header}")

        # Optional: close browser
        #self.driver.quit()

