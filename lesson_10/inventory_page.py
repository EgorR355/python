from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class InventoryPage:
    """Page Object для страницы каталога товаров."""

    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver: WebDriver) -> None:
        """Инициализация страницы каталога."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def add_to_cart(self, product_id: str) -> None:
        """Добавить товар в корзину по идентификатору."""
        locator = (By.ID, f"add-to-cart-{product_id}")
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def go_to_cart(self) -> None:
        """Перейти в корзину."""
        self.wait.until(EC.element_to_be_clickable(self.CART_LINK)).click()
