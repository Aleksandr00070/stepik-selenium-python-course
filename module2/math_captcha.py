import math
import time

from selenium import webdriver
from selenium.webdriver.common.by import By


def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))


def test_math_captcha():
    link = "https://suninjuly.github.io/math.html"
    browser = webdriver.Chrome()
    try:
        browser.get(link)
        x = browser.find_element(By.CSS_SELECTOR, "#input_value").text
        browser.find_element(By.CSS_SELECTOR, "#answer").send_keys(calc(x))
        browser.find_element(By.CSS_SELECTOR, "#robotCheckbox").click()
        browser.find_element(By.CSS_SELECTOR, "#robotsRule").click()
        browser.find_element(By.CSS_SELECTOR, "button.btn").click()
        time.sleep(5)
    finally:
        browser.quit()
