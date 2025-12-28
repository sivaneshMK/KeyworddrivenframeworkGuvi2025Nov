import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class CommonKeywords:

    def __init__(self):
        self.driver = None

    def open_browser(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    def launch_url(self, url):
        self.driver.get(url)

    def click(self, locator):
        print(locator)
        time.sleep(10)
        self.driver.find_element(By.XPATH, locator).click()

    def enter_text(self, locator, value):
        print(locator, value)
        time.sleep(10)
        self.driver.find_element(By.XPATH, locator).send_keys(value)

    def verify_text(self, locator, expected_text):
        assert self.driver.find_element(By.XPATH, locator).text == expected_text, "The Text is not Matched"
