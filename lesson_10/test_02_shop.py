import allure

from cart_page import CartPage
from checkout_page import CheckoutPage
from inventory_page import InventoryPage
from login_page import LoginPage


@allure.title("SauceDemo: оформление заказа и проверка итоговой суммы")
@allure.description(
    "Вход в SauceDemo, добавление трёх товаров в корзину, оформление заказа "
    "и проверка итоговой суммы $58.29."
)
@allure.feature("Оформление заказа")
@allure.severity(allure.severity_level.CRITICAL)
def test_saucedemo_checkout_total(firefox_driver):
    login_page = LoginPage(firefox_driver)

    with allure.step("Открыть страницу входа"):
        login_page.open()

    with allure.step("Выполнить вход как standard_user"):
        login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(firefox_driver)

    with allure.step("Добавить товары в корзину"):
        products = [
            "sauce-labs-backpack",
            "sauce-labs-bolt-t-shirt",
            "sauce-labs-onesie",
        ]
        for product in products:
            inventory_page.add_to_cart(product)

    with allure.step("Перейти в корзину"):
        inventory_page.go_to_cart()

    cart_page = CartPage(firefox_driver)

    with allure.step("Нажать «Checkout»"):
        cart_page.checkout()

    checkout_page = CheckoutPage(firefox_driver)

    with allure.step("Заполнить форму данными покупателя"):
        checkout_page.fill_form("Иван", "Петров", "123456")

    with allure.step("Перейти к подтверждению заказа"):
        checkout_page.continue_to_overview()

    with allure.step("Проверить итоговую сумму"):
        total_text = checkout_page.get_total()
        assert "$58.29" in total_text, (
            f"Ожидалась итоговая сумма $58.29, получено: {total_text}"
        )
