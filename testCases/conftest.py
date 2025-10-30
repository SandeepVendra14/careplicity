import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import undetected_chromedriver as uc
from seleniumbase import Driver

@pytest.fixture()
def setup():
    driver = Driver(uc=True, headless=False)
    #driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    yield driver
    driver.quit()