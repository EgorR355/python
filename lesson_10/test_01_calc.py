import allure
from calculator_page import CalculatorPage


@allure.title("Медленный калькулятор: 7 + 8 = 15 с задержкой 45 сек")
@allure.description(
    "Проверка работы медленного калькулятора: устанавливаем задержку 45 секунд"
    "и проверяем, что результат сложения 7 + 8 равен 15."
)
@allure.feature("Калькулятор")
@allure.severity(allure.severity_level.NORMAL)
def test_slow_calculator(chrome_driver):
    page = CalculatorPage(chrome_driver)

    with allure.step("Открыть страницу калькулятора"):
        page.open()

    with allure.step("Установить задержку 45 секунд"):
        page.set_delay(45)

    with allure.step("Ввести выражение 7 + 8 ="):
        page.click_button("7")
        page.click_button("+")
        page.click_button("8")
        page.click_button("=")

    with allure.step("Дождаться результата 15"):
        page.wait_for_result("15")

    with allure.step("Проверить, что на экране отображается 15"):
        assert page.get_screen_text() == "15", (
            f"Ожидался результат 15, получено: {page.get_screen_text()}"
        )
