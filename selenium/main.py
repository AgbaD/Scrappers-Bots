#!usr/bin/python


from selenium import webdriver
import os

import utils.transport
import utils.session
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PATH = "".join([BASE_DIR, '/chromedriver'])
driver = webdriver.Firefox(PATH)

driver.get("http://damilareagba.com")
