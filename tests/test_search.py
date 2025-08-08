from selenium import webdriver
import time

def test_search():
    driver = webdriver.Chrome()
    driver.get("http://localhost:8000/")
    search_box = driver.find_element("name", "q")
    search_box.send_keys("game")
    search_box.submit()
    time.sleep(2)
    assert "Results" in driver.page_source or "Product" in driver.page_source
    driver.quit()
