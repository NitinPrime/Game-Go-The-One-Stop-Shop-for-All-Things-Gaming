from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_logout():
    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)

    # Go to home page
    driver.get("http://localhost:8000/")

    # Scroll and click Login
    login_link = wait.until(EC.presence_of_element_located((By.XPATH, "//a[contains(text(),'Login')]")))
    driver.execute_script("arguments[0].scrollIntoView(true);", login_link)
    driver.execute_script("arguments[0].click();", login_link)

    # Login
    wait.until(EC.presence_of_element_located((By.NAME, "username"))).send_keys("user1")
    driver.find_element(By.NAME, "password").send_keys("user1@123A")
    login_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']")))
    driver.execute_script("arguments[0].click();", login_button)


    # Logout
    logout_link = wait.until(EC.presence_of_element_located((By.XPATH, "//a[contains(text(),'Logout')]")))
    driver.execute_script("arguments[0].scrollIntoView(true);", logout_link)
    driver.execute_script("arguments[0].click();", logout_link)

    # Assert that user is logged out (login link visible again)
    assert wait.until(EC.presence_of_element_located((By.XPATH, "//a[contains(text(),'Login')]")))

    driver.quit()
