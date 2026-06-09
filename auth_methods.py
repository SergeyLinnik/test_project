 
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class AuthMethods:
    def login_to_saucedemo(self, driver, username="standard_user", password="secret_sauce"):
        login_field = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, "user-name"))
        )
        login_field.send_keys(username)
        
        password_field = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, "password"))
        )
        password_field.send_keys(password)
        
        login_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, "login-button"))
        )
        login_button.click()