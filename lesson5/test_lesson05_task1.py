from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "https://httpbin.qa-territory.online"

def test_navigation():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)

    try:
        driver.get(BASE_URL)
        wait.until(lambda d: d.current_url.startswith(BASE_URL))

        start_url = driver.current_url.rstrip("/")

        link = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "HTML Form")))
        link.click()

        wait.until(EC.url_contains("/forms/post"))
        assert driver.current_url.rstrip("/").endswith("/forms/post"), \
            f"Ожидался URL, оканчивающийся на /forms/post, получен: {driver.current_url}"

        driver.back()
        wait.until(lambda d: d.current_url.rstrip("/") == start_url)
        assert driver.current_url.rstrip("/") == start_url, \
            f"Ожидался {start_url}, получен: {driver.current_url}"
    finally:
        driver.quit()
