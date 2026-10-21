from locators.saucedemo_locators import LoginPageLocators


def test_invalid_login(driver):
    """Сценарий: Неуспешная авторизация"""
    driver.get("https://www.saucedemo.com/")

    # 1. Ввод неправильных данных
    driver.find_element(*LoginPageLocators.USERNAME_INPUT).send_keys("invalid_user")
    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys("wrong_password")
    driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()

    # 2. Проверка сообщения об ошибке
    error_message = driver.find_element(*LoginPageLocators.ERROR_MESSAGE).text
    expected_text = "Epic sadface: Username and password do not match any user in this service"
    assert expected_text in error_message, f"Неверный текст ошибки. Получено: {error_message}"