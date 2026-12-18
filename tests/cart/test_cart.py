from selenium.webdriver.common.by import By
from locators.saucedemo_locators import InventoryPageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_clear_cart(authorized_driver):
    """Сценарий: Очистка корзины"""
    driver = authorized_driver

    # 1. Добавить товар в корзину
    driver.find_element(By.CSS_SELECTOR, "[data-test='add-to-cart-sauce-labs-backpack']").click()

    # 2. Открыть корзину
    driver.find_element(*InventoryPageLocators.CART_ICON).click()

    # 3. Очистить корзину (удалить товар)
    driver.find_element(By.CSS_SELECTOR, "#remove-sauce-labs-backpack").click()

    # 4. Проверить, что корзина пуста
    cart_items = driver.find_elements(By.CLASS_NAME, "cart_item")
    assert len(cart_items) == 0, "Корзина не пуста после удаления!"

    # 5. Проверка возврата на страницу товаров
    continue_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "#continue-shopping"))
    )
    continue_btn.click()

    # ЖДЕМ, пока URL изменится на inventory.html (до 10 секунд)
    WebDriverWait(driver, 10).until(
        EC.url_contains("inventory.html")
    )
    assert "inventory.html" in driver.current_url, "Не произошел возврат на страницу товаров!"