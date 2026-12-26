import time

from selenium import webdriver
from selenium.webdriver.common.by import By


def test_guest_can_submit_simple_form():
    link = "http://suninjuly.github.io/simple_form_find_task.html"
    browser = webdriver.Chrome()
    try:
        browser.get(link)
        browser.find_element(By.NAME, "first_name").send_keys("Ivan")
        browser.find_element(By.NAME, "last_name").send_keys("Petrov")
        browser.find_element(By.CLASS_NAME, "city").send_keys("Smolensk")
        browser.find_element(By.ID, "country").send_keys("Russia")
        browser.find_element(By.CSS_SELECTOR, "button.btn").click()
        time.sleep(5)
    finally:
        browser.quit()
