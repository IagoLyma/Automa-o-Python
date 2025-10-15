from selenium import webdriver
import time

drive = webdriver.Chrome()
drive.get("https://python.org")

time.sleep(2)
drive.save_screenshot("site_python.png")

drive.quit