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
        """Инициализация драйвера и базовых настроек"""
        self.driver: Optional[webdriver.Chrome] = None
        self.base_url: str = "https://www.saucedemo.com/"
    
    def setup_browser(self) -> None:
        """
        Метод для настройки и открытия браузера
        Отвечает только за создание драйвера
        """
        options = webdriver.ChromeOptions()
        options.add_experimental_option("detach", True)
        
        self.driver = webdriver.Chrome(
            options=options,
            service=ChromeService(ChromeDriverManager().install())
        )
        self.driver.set_window_size(1920, 1080)
        print("✓ Браузер открыт")
    
    def open_website(self) -> None:
        """
        Метод для открытия сайта
        Отвечает только за переход на нужный URL
        """
        if self.driver:
            self.driver.get(self.base_url)
            print(f"✓ Сайт {self.base_url} открыт")
    
    def login(self, username: str = "standard_user", password: str = "secret_sauce") -> None:
        """
        Метод для авторизации на сайте
        Отвечает только за ввод логина, пароля и нажатие кнопки
        
        Args:
            username: Имя пользователя
            password: Пароль
        """
        if self.driver:
            # Ввод логина
            WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.ID, "user-name"))
            ).send_keys(username)
            
            # Ввод пароля
            WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.ID, "password"))
            ).send_keys(password)
            
            # Нажатие кнопки Login
            WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.ID, "login-button"))
            ).click()
            
            print("✓ Авторизация выполнена")
    
    def wait_for_inventory_page(self) -> None:
        """Ожидание загрузки страницы с товарами"""
        if self.driver:
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.CLASS_NAME, "inventory_list"))
            )
            print("✓ Страница товаров загружена")
    
    def select_first_product(self) -> None:
        """Выбор первого товара из каталога"""
        if self.driver:
            product = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.CLASS_NAME, "inventory_item_name"))
            )
            product_name = product.text
            product.click()
            print(f"✓ Выбран товар: {product_name}")
    
    def test_select_product(self) -> None:
        """
        Основной тестовый метод
        Последовательно вызывает все необходимые шаги
        """
        print("\n" + "="*50)
        print("ЗАПУСК ТЕСТА")
        print("="*50 + "\n")
        
        self.setup_browser()
        self.open_website()
        self.login()
        self.wait_for_inventory_page()
        self.select_first_product()
        
        print("\n" + "="*50)
        print("ТЕСТ ВЫПОЛНЕН")
        print("="*50)



# ============================================================================
# ЗАДАЧА 3: СОЗДАТЬ ЭКЗЕМПЛЯР КЛАССА И ВЫЗВАТЬ МЕТОД КЛАССА
# ============================================================================

if __name__ == "__main__":
    # Создание экземпляра класса
    test_runner = TestSaucedemo()
    
    # Вызов метода класса
    test_runner.test_select_product()
