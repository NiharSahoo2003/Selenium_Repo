from selenium import webdriver
from selenium.webdriver.common.service import Service
from selenium.webdriver.common.by import By
import time

cService = webdriver.ChromeService(executable_path="C:\Program Files (x86)\chromedriver.exe")
driver = webdriver.Chrome(service=cService)
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")


driver.find_element(By.NAME,"username").send_keys("Admin")
driver.find_element(By.NAME,"password").send_keys("admin123")
driver.find_element(By.CLASS_NAME,"oxd-button oxd-button--medium oxd-button--main orangehrm-login-button").click()

res_title = driver.title
act_title = "OrangeHRM"
if(res_title==act_title):
    print("Test Case passed.")
else:
    print("Test Case Failed.")
time.sleep(200)
driver.close()