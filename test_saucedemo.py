# ============================================================================
# ЗАДАЧА 1: ИМПОРТИРОВАТЬ НЕОБХОДИМЫЕ БИБЛИОТЕКИ И МОДУЛИ
# ============================================================================

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

from typing import Optional



# ============================================================================
# ЗАДАЧА 2: СОЗДАТЬ ОБЩИЙ КЛАСС (С ПРИНЦИПОМ SOLID - ЕДИНСТВЕННАЯ ОТВЕТСТВЕННОСТЬ)
# ============================================================================

class TestSaucedemo:
    """
    Класс для тестирования интернет-магазина Saucedemo
    Каждый метод отвечает за одну конкретную задачу (принцип SOLID)
    """
    
    def __init__(self) -> None:
        """Инициализация драйвера"""
        self.driver: Optional[webdriver.Chrome] = None
        self.base_url: str = "https://www.saucedemo.com/"
    
    def setup_browser(self) -> None:
        """Открытие браузера и настройка окна"""
        options = webdriver.ChromeOptions()
        options.add_experimental_option("detach", True)
        
        self.driver = webdriver.Chrome(
            options=options,
            service=ChromeService(ChromeDriverManager().install())
        )
        self.driver.set_window_size(1920, 1080)
        print("   ✓ Браузер открыт")
    
    def open_website(self) -> None:
        """Открытие сайта"""
        self.driver.get(self.base_url)
        print(f"   ✓ Сайт {self.base_url} открыт")
    
    def enter_login(self, username: str = "standard_user") -> None:
        """
        Ввод логина
        
        Args:
            username: Имя пользователя
        """
        login_field = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.ID, "user-name"))
        )
        login_field.send_keys(username)
        print(f"   ✓ Логин '{username}' введен")
    
    def enter_password(self, password: str = "secret_sauce") -> None:
        """
        Ввод пароля
        
        Args:
            password: Пароль
        """
        password_field = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.ID, "password"))
        )
        password_field.send_keys(password)
        print("   ✓ Пароль введен")
    
    def click_login_button(self) -> None:
        """Нажатие кнопки Login"""
        login_button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.ID, "login-button"))
        )
        login_button.click()
        print("   ✓ Кнопка Login нажата")
    
    def wait_for_inventory_page(self) -> None:
        """Ожидание загрузки страницы с товарами"""
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, "inventory_list"))
        )
        print("   ✓ Страница товаров загружена")
    
    def select_product_from_catalog(self) -> None:
        """Выбор продукта из каталога"""
        product = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.CLASS_NAME, "inventory_item_name"))
        )
        product_name = product.text
        product.click()
        print(f"   ✓ Выбран продукт: '{product_name}'")
    
    def add_product_to_cart(self) -> None:
        """Добавление товара в корзину"""
        add_button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Add to cart')]"))
        )
        add_button.click()
        print("   ✓ Товар добавлен в корзину")
    
    def go_to_cart(self) -> None:
        """Переход в корзину"""
        cart_icon = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link"))
        )
        cart_icon.click()
        print("   ✓ Переход в корзину выполнен")
    
    def verify_in_cart(self) -> None:
        """Проверка, что находимся на странице корзины"""
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, "cart_list"))
        )
        
        if "cart.html" in self.driver.current_url:
            print("   ✓ УСПЕХ! Мы находимся на странице корзины")
        else:
            print("   ✗ ОШИБКА! Мы не на странице корзины")
    
    def run_full_test(self) -> None:
        """
        Основной метод, запускающий полный тест
        Последовательно вызывает все шаги
        """
        print("\n" + "="*55)
        print(" НАЧАЛО ТЕСТА: ЛОГИН И КОРЗИНА")
        print("="*55 + "\n")
        
        self.setup_browser()
        self.open_website()
        self.enter_login()
        self.enter_password()
        self.click_login_button()
        self.wait_for_inventory_page()
        self.select_product_from_catalog()
        self.add_product_to_cart()
        self.go_to_cart()
        self.verify_in_cart()
        
        print("\n" + "="*55)
        print(" ТЕСТ УСПЕШНО ЗАВЕРШЕН")
        print("="*55)



# ============================================================================
# ЗАДАЧА 3: СОЗДАТЬ ЭКЗЕМПЛЯР КЛАССА И ВЫЗВАТЬ МЕТОД КЛАССА
# ============================================================================

if __name__ == "__main__":
    # Создание экземпляра класса
    test_runner = TestSaucedemo()
    
    # Вызов метода класса
    test_runner.run_full_test()
