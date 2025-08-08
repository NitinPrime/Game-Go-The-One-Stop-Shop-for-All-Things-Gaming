from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def test_login():
    driver = webdriver.Chrome()
    driver.get("http://localhost:8000/")

    time.sleep(2)

    # ✅ Find the Login link
    login_link = driver.find_element(By.XPATH, "//a[contains(text(), 'Login')]")

    # ✅ Scroll into view before clicking
    driver.execute_script("arguments[0].scrollIntoView(true);", login_link)
    time.sleep(1)
    login_link.click()

    time.sleep(2)  # Wait for login page to load

    # ✅ Enter credentials
    username_field = driver.find_element(By.ID, "id_username")
    password_field = driver.find_element(By.ID, "id_password")

    username_field.send_keys("user1")
    password_field.send_keys("user1@123A")

    # ✅ Submit the form
    driver.find_element(By.XPATH, "//button[@type='submit']").click()

    time.sleep(2)

    assert "Logout" in driver.page_source or "Welcome" in driver.page_source
    driver.quit()
