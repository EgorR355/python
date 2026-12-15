from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CalculatorPage:
    """Page Object для страницы медленного калькулятора."""

    URL = "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html"

    DELAY_INPUT = (By.ID, "delay")
    SCREEN = (By.CSS_SELECTOR, ".screen")

    def __init__(self, driver: WebDriver) -> None:
        """Инициализация страницы калькулятора."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 60)

    def open(self) -> None:
        """Открыть страницу калькулятора."""
        self.driver.get(self.URL)

    def set_delay(self, seconds: int) -> None:
        """Установить задержку вычисления в секундах."""
        delay_input = self.wait.until(
            EC.visibility_of_element_located(self.DELAY_INPUT)
        )
        delay_input.clear()
        delay_input.send_keys(str(seconds))

    def click_button(self, label: str) -> None:
        """Нажать кнопку калькулятора по её тексту."""
        locator = (By.XPATH, f"//span[text()='{label}']")
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def get_screen_text(self) -> str:
        """Получить текст с экрана калькулятора."""
        return self.driver.find_element(*self.SCREEN).text

    def wait_for_result(self, expected_text: str) -> bool:
        """Дождаться появления ожидаемого текста на экране."""
        return self.wait.until(
            EC.text_to_be_present_in_element(self.SCREEN, expected_text)
        )
