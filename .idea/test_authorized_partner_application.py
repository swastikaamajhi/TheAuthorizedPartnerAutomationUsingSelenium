from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time

chrome_Options=Options()
chrome_Options.add_argument("--start-maximized")

driver=webdriver.Chrome(options=chrome_Options)
wait=WebDriverWait(driver, 10)

driver.get('https://authorized-partner.vercel.app/')
