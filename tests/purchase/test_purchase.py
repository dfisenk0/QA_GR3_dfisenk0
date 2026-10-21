from selenium.webdriver.common.by import By
from locators.saucedemo_locators import InventoryPageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_successful_purchase(authorized_driver):
    """Сценарий: Успешная покупка"""
    driver = authorized_driver

    # 1. Добавить товар в корзину
    driver.find_element(By.CSS_SELECTOR, "[data-test='add-to-cart-sauce-labs-backpack']").click()

    # 2. Перейти в корзину
    driver.find_element(*InventoryPageLocators.CART_ICON).click()

    # 3. Оформить покупку
    driver.find_element(By.CSS_SELECTOR, "#checkout").click()

    # 4. Заполнить поля (ждем загрузки формы)
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "first-name")))
    driver.find_element(By.CSS_SELECTOR, "#first-name").send_keys("John")
    driver.find_element(By.CSS_SELECTOR, "#last-name").send_keys("Doe")
    driver.find_element(By.CSS_SELECTOR, "#postal-code").send_keys("123456")
    driver.find_element(By.CSS_SELECTOR, "#continue").click()

    # 5. Завершить покупку (ждем загрузки страницы обзора)
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#finish")))
    driver.find_element(By.CSS_SELECTOR, "#finish").click()

    # 6. Проверка (ЖДЕМ появления заголовка)
    complete_header = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "complete-header"))
    ).text

    assert complete_header == "Thank you for your order!", "Сообщение об успешной покупке не появилось!"