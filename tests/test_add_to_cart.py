from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def test_add_to_cart():
    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 15)

    driver.get("http://localhost:8000/")

    try:
        # Wait for the first "View Details" button
        view_button = wait.until(
            EC.presence_of_element_located((By.XPATH, "//a[contains(@href, '/product/') and contains(., 'View')]"))
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", view_button)
        time.sleep(1)  # Give time for scroll animation or lazy-loads

        try:
            # Try regular click first
            view_button.click()
        except:
            # Fallback to JavaScript click
            driver.execute_script("arguments[0].click();", view_button)

    except Exception as e:
        driver.save_screenshot("add_to_cart_view_fail.png")
        driver.quit()
        raise AssertionError(f"❌ Could not open product detail page: {e}")

    try:
        # Wait for Add to Cart button on product page
        add_button = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Add to Cart')]"))
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", add_button)
        time.sleep(1)

        try:
            add_button.click()
        except:
            driver.execute_script("arguments[0].click();", add_button)

        # Wait a moment for UI update or redirect
        time.sleep(3)

        # Check if redirected to cart or confirmation message is shown
        current_url = driver.current_url
        driver.save_screenshot("add_to_cart_result.png")

        assert "/cart/" in current_url or "added" in driver.page_source.lower(), \
            f"❌ Add to Cart may have failed. URL: {current_url}"

        print("✅ Product added to cart successfully.")

    except Exception as e:
        driver.save_screenshot("add_to_cart_button_fail.png")
        raise AssertionError(f"❌ Add to Cart failed: {e}")
    finally:
        driver.quit()
