from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def test_admin_panel_access():
    driver = webdriver.Chrome()
    driver.get("http://localhost:8000/admin/")

    username_field = driver.find_element(By.NAME, "username")
    password_field = driver.find_element(By.NAME, "password")

    username_field.send_keys("22i338")
    password_field.send_keys("123")

    driver.find_element(By.XPATH, "//input[@value='Log in']").click()
    time.sleep(2)

    assert "Site administration" in driver.page_source
    driver.quit()
