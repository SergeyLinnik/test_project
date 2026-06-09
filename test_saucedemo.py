from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from typing import Optional
from auth_methods import AuthMethods


class TestSaucedemo:
    def __init__(self) -> None:
        self.driver: Optional[webdriver.Chrome] = None
        self.base_url: str = "https://www.saucedemo.com/"
        self.auth: AuthMethods = AuthMethods()
    
    def setup_browser(self) -> None:
        options = webdriver.ChromeOptions()
        options.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(options=options, service=ChromeService(ChromeDriverManager().install()))
        self.driver.set_window_size(1920, 1080)
        print("   ✓ Браузер открыт")
    
    def open_website(self) -> None:
        self.driver.get(self.base_url)
        print(f"   ✓ Сайт {self.base_url} открыт")
    
    def perform_login(self) -> None:
        self.auth.login_to_saucedemo(self.driver)
    
    def wait_for_inventory_page(self) -> None:
        WebDriverWait(self.driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, "inventory_list")))
        print("   ✓ Страница товаров загружена")
    
    def select_product_from_catalog(self) -> None:
        product = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.CLASS_NAME, "inventory_item_name")))
        product_name = product.text
        product.click()
        print(f"   ✓ Выбран продукт: '{product_name}'")
    
    def add_product_to_cart(self) -> None:
        add_button = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Add to cart')]")))
        add_button.click()
        print("   ✓ Товар добавлен в корзину")
    
    def go_to_cart(self) -> None:
        cart_icon = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link")))
        cart_icon.click()
        print("   ✓ Переход в корзину выполнен")
    
    def verify_in_cart(self) -> None:
        WebDriverWait(self.driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, "cart_list")))
        if "cart.html" in self.driver.current_url:
            print("   ✓ УСПЕХ! Мы находимся на странице корзины")
        else:
            print("   ✗ ОШИБКА! Мы не на странице корзины")
    
    def run_full_test(self) -> None:
        print("\n" + "="*55)
        print(" НАЧАЛО ТЕСТА: ЛОГИН И КОРЗИНА")
        print("="*55 + "\n")
        self.setup_browser()
        self.open_website()
        self.perform_login()
        self.wait_for_inventory_page()
        self.select_product_from_catalog()
        self.add_product_to_cart()
        self.go_to_cart()
        self.verify_in_cart()
        print("\n" + "="*55)
        print(" ТЕСТ УСПЕШНО ЗАВЕРШЕН")
        print("="*55)


if __name__ == "__main__":
    test_runner = TestSaucedemo()
    test_runner.run_full_test()