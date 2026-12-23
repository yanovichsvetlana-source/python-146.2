from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_multiple_elements():
    driver = webdriver.Chrome()
    driver.get("https://httpbin.qa-territory.online/links/10")
    wait = WebDriverWait(driver, 10)

    try:
        links = wait.until(
            EC.presence_of_all_elements_located((By.TAG_NAME, "a"))
        )

        assert len(links) == 9, (
            f"Ожидалось 9 ссылок, найдено: {len(links)}"
        )

        for index, link in enumerate(links):
            assert link.is_displayed(), (
                f"Ссылка №{index + 1} не отображается на странице"
            )

        first_link_text = links[0].text
        assert "1" in first_link_text, (
            f"Текст первой ссылки не содержит '1'. Получено: '{first_link_text}'"
        )
    finally:
        driver.quit()
