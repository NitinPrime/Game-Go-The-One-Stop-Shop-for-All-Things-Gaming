import pytest
from selenium import webdriver

@pytest.mark.smoke
def test_homepage_title():
    driver = webdriver.Chrome()
    driver.get("http://localhost:8000/")

    assert "AC_COMM" in driver.title

    driver.quit()
