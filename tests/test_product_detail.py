import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_product_detail_page():
    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 15)

    # Step 1: Go to homepage
    driver.get("http://localhost:8000/")

    try:
        # Step 2: Wait for and scroll to 'View Details' button
        view_button = wait.until(
            EC.presence_of_element_located((By.XPATH, "//a[contains(@href, '/product/') and contains(., 'View')]"))
        )
        driver.execute_script("arguments[0].scrollIntoView(true);", view_button)

        # Step 3: Click the 'View Details' button
        wait.until(
            EC.element_to_be_clickable((By.XPATH, "//a[contains(@href, '/product/') and contains(., 'View')]"))
        ).click()
    except Exception as e:
        driver.save_screenshot("product_detail_error.png")
        driver.quit()
        raise AssertionError(f"❌ Failed to click 'View Details' button: {e}")

    try:
        # Step 4: Wait until URL changes to product detail page
        WebDriverWait(driver, 5).until(lambda d: "/product/" in d.current_url)
        print("✅ Navigated to:", driver.current_url)

        # Optional: Wait for JS to load contents
        time.sleep(3)

        # Step 5: Try checking all heading tags (h1, h2, h3)
        heading_tags = ["h1", "h2", "h3"]
        found = False

        for tag in heading_tags:
            elements = driver.find_elements(By.TAG_NAME, tag)
            print(f"\nChecking <{tag}> elements: found {len(elements)}")
            for idx, el in enumerate(elements):
                print(f"[{tag} #{idx}] text='{el.text}', visible={el.is_displayed()}")
                if el.is_displayed() and el.text.strip():
                    found = True

        # Screenshot before quitting
        driver.save_screenshot("product_detail_check.png")
        driver.quit()

        assert found, "❌ No visible heading (h1/h2/h3) with text found on detail page"

    except Exception as e:
        driver.save_screenshot("product_heading_missing.png")
        driver.quit()
        raise AssertionError(f"❌ Error verifying product detail heading: {e}")
