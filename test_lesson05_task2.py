from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "https://httpbin.qa-territory.online"

def test_form_submission():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)

    try:
        driver.get(f"{BASE_URL}/forms/post")
        wait.until(lambda d: d.current_url.startswith(BASE_URL))

        name_input = wait.until(EC.element_to_be_clickable((By.NAME, "custname")))
        name_input.clear()
        name_input.send_keys("Alex")

        submit_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Submit')]")))
        submit_btn.click()

        # Проверяем, что URL изменился
        wait.until(lambda d: d.current_url != f"{BASE_URL}/forms/post")
        assert driver.current_url != f"{BASE_URL}/forms/post", \
            f"Ожидалось изменение URL, но остался тот же: {driver.current_url}"
    finally:
        driver.quit()
