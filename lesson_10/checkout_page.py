from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CheckoutPage:
    """Page Object для страницы оформления заказа."""

    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    TOTAL_LABEL = (By.CLASS_NAME, "summary_total_label")

    def __init__(self, driver: WebDriver) -> None:
        """Инициализация страницы оформления заказа."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def fill_form(
            self, first_name: str, last_name: str, postal_code: str) -> None:
        """Заполнить форму данными покупателя."""
        self.wait.until(
            EC.visibility_of_element_located(self.FIRST_NAME_INPUT)
        ).send_keys(first_name)
        self.driver.find_element(*self.LAST_NAME_INPUT).send_keys(last_name)
        self.driver.find_element(*self.POSTAL_CODE_INPUT).send_keys(postal_code)

    def continue_to_overview(self) -> None:
        """Перейти к странице подтверждения заказа."""
        self.wait.until(
            EC.element_to_be_clickable(self.CONTINUE_BUTTON)
        ).click()

    def get_total(self) -> str:
        """Получить текст итоговой суммы заказа."""
        total_element = self.wait.until(
            EC.visibility_of_element_located(self.TOTAL_LABEL)
        )
        return total_element.text
