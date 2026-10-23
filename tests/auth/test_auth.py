import allure
from locators.saucedemo_locators import LoginPageLocators

@allure.suite("Сценарии авторизации SauceDemo")
class TestAuth:

    @allure.title("Неуспешная авторизация с неверными данными")
    @allure.severity(allure.severity_level.NORMAL)
    def test_invalid_login(self, driver):
        with allure.step("Открыть страницу авторизации"):
            driver.get("https://www.saucedemo.com/")

        with allure.step("Ввести неверные данные"):
            driver.find_element(*LoginPageLocators.USERNAME_INPUT).send_keys("invalid_user")
            driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys("wrong_password")
            driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()

        with allure.step("Проверить сообщение об ошибке"):
            error_message = driver.find_element(*LoginPageLocators.ERROR_MESSAGE).text
            expected_text = "Epic sadface: Username and password do not match any user in this service"
            assert expected_text in error_message, f"Неверный текст ошибки. Получено: {error_message}"
