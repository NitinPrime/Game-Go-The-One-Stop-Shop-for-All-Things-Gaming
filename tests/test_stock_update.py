from selenium import webdriver
import time

def test_admin_update_stock():
    driver = webdriver.Chrome()
    driver.get("http://localhost:8000/admin/")
    driver.find_element("name", "username").send_keys("ac")
    driver.find_element("name", "password").send_keys("ac")
    driver.find_element("xpath", "//input[@type='submit']").click()
    driver.find_element("link text", "Products").click()
    driver.find_element("link text", "Change").click()
    stock_field = driver.find_element("name", "stock")
    stock_field.clear()
    stock_field.send_keys("10")
    driver.find_element("name", "_save").click()
    assert "was changed successfully" in driver.page_source
    driver.quit()
