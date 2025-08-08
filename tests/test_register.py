from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import random

def test_user_registration():
    driver = webdriver.Chrome()
    driver.get("http://localhost:8000/register/")

    rand = random.randint(1000, 9999)
    username = f"testuser{rand}"
    email = f"test{rand}@example.com"
    
    driver.find_element(By.NAME, "username").send_keys(username)
    driver.find_element(By.NAME, "email").send_keys(email)
    driver.find_element(By.NAME, "password1").send_keys("StrongTest@123")
    driver.find_element(By.NAME, "password2").send_keys("StrongTest@123")
    
    driver.find_element(By.XPATH, "//button[contains(text(),'Register')]").click()
    
    time.sleep(2)
    assert "Logout" in driver.page_source or "Welcome" in driver.page_source

    driver.quit()
