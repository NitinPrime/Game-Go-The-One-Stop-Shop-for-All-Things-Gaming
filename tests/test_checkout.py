from selenium import webdriver
import time

def test_checkout_flow():
    driver = webdriver.Chrome()
    driver.get("http://localhost:8000/login/")
    driver.find_element("name", "username").send_keys("ac")
    driver.find_element("name", "password").send_keys("ac")
    driver.find_element("xpath", "//button[@type='submit']").click()
    driver.get("http://localhost:8000/cart/")
    driver.find_element("xpath", "//a[contains(text(),'Checkout')]").click()
    time.sleep(2)
    assert "Order" in driver.page_source
    driver.quit()
