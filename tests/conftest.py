import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from locators.saucedemo_locators import LoginPageLocators, InventoryPageLocators


@pytest.fixture
def driver():
    """Фикстура для запуска и закрытия браузера"""
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    driver.implicitly_wait(5)  # Неявное ожидание на 5 секунд
    yield driver
    driver.quit()


@pytest.fixture
def authorized_driver(driver):
    """Фикстура для авторизации под стандартным пользователем"""
    driver.get("https://www.saucedemo.com/")
    driver.find_element(*LoginPageLocators.USERNAME_INPUT).send_keys("standard_user")
    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys("secret_sauce")
    driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()

    # Проверяем, что вошли
    assert driver.find_element(*InventoryPageLocators.PAGE_TITLE).text == "Products"
    return driver