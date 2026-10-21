from selenium.webdriver.common.by import By
from locators.saucedemo_locators import InventoryPageLocators


def test_successful_purchase(authorized_driver):
    """Сценарий: Успешная покупка"""
    driver = authorized_driver

    # 1. Выбрать товар и добавить в корзину
    driver.find_element(By.CSS_SELECTOR, "[data-test='add-to-cart-sauce-labs-backpack']").click()

    # 2. Перейти в корзину
    driver.find_element(*InventoryPageLocators.CART_ICON).click()

    # 3. Оформить покупку (Checkout)
    driver.find_element(By.CSS_SELECTOR, "#checkout").click()

    # 4. Заполнить поля
    driver.find_element(By.CSS_SELECTOR, "#first-name").send_keys("John")
    driver.find_element(By.CSS_SELECTOR, "#last-name").send_keys("Doe")
    driver.find_element(By.CSS_SELECTOR, "#postal-code").send_keys("123456")
    driver.find_element(By.CSS_SELECTOR, "#continue").click()

    # 5. Завершить покупку
    driver.find_element(By.CSS_SELECTOR, "#finish").click()

    # 6. Проверка успешного завершения (Assert)
    complete_header = driver.find_element(By.CLASS_NAME, "complete-header").text
    assert complete_header == "Thank you for your order!", "Сообщение об успешной покупке не появилось!"