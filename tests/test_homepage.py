from selenium import webdriver
from selenium.webdriver.common.by import By

def test_homepage_load():
    driver = webdriver.Chrome()
    driver.get("http://localhost:8000/")

    # Check if correct title is loaded
    assert "AC_COMM" in driver.title or "Home" in driver.title

    driver.quit()
