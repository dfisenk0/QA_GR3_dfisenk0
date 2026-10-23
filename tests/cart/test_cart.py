import allure
from selenium.webdriver.common.by import By
from locators.saucedemo_locators import InventoryPageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@allure.suite("Сценарии корзины SauceDemo")
class TestCart:

    @allure.title("Удаление товара из корзины и возврат на главную")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_clear_cart(self, authorized_driver):
        driver = authorized_driver

        with allure.step("Добавить товар в корзину"):
            driver.find_element(By.CSS_SELECTOR, "[data-test='add-to-cart-sauce-labs-backpack']").click()

        with allure.step("Открыть корзину"):
            driver.find_element(*InventoryPageLocators.CART_ICON).click()

        with allure.step("Удалить товар из корзины"):
            driver.find_element(By.CSS_SELECTOR, "#remove-sauce-labs-backpack").click()

        with allure.step("Проверить, что корзина пуста"):
            cart_items = driver.find_elements(By.CLASS_NAME, "cart_item")
            assert len(cart_items) == 0, "Корзина не пуста после удаления!"

        with allure.step("Нажать 'Continue Shopping' и проверить возврат"):
            continue_btn = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "#continue-shopping"))
            )
            continue_btn.click()
            WebDriverWait(driver, 10).until(EC.url_contains("inventory.html"))
            assert "inventory.html" in driver.current_url, "Не произошел возврат на страницу товаров!"
