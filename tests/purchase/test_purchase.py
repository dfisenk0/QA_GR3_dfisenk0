import allure
from selenium.webdriver.common.by import By
from locators.saucedemo_locators import InventoryPageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@allure.suite("Сценарии покупки SauceDemo")
class TestPurchase:

    @allure.title("Успешное оформление заказа")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_successful_purchase(self, authorized_driver):
        driver = authorized_driver

        with allure.step("Добавить товар в корзину"):
            driver.find_element(By.CSS_SELECTOR, "[data-test='add-to-cart-sauce-labs-backpack']").click()

        with allure.step("Перейти в корзину"):
            driver.find_element(*InventoryPageLocators.CART_ICON).click()

        with allure.step("Перейти к оформлению"):
            driver.find_element(By.CSS_SELECTOR, "#checkout").click()

        with allure.step("Заполнить форму доставки"):
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "first-name")))
            driver.find_element(By.CSS_SELECTOR, "#first-name").send_keys("John")
            driver.find_element(By.CSS_SELECTOR, "#last-name").send_keys("Doe")
            driver.find_element(By.CSS_SELECTOR, "#postal-code").send_keys("123456")
            driver.find_element(By.CSS_SELECTOR, "#continue").click()

        with allure.step("Завершить покупку"):
            WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#finish"))).click()

        with allure.step("Проверить сообщение об успехе"):
            complete_header = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CLASS_NAME, "complete-header"))
            ).text
            assert complete_header == "Thank you for your order!", "Сообщение об успешной покупке не появилось!"
