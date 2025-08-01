from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

# Inicializamos drive para poder usarlo
def inicializarDriver():
    driver = webdriver.Firefox()
    return driver

def login(driver):
    input_numero = driver.find_element(By.ID, "amount")  # Ejemplo con ID
    input_numero.send_keys("12345")

  

    dropdown = driver.find_element(By.ID, "fromcurrency")
    dropdown.click()

    
    currency1 = driver.find_element(By.ID, "select-options-db7620cd-3654-73d2-37bb-c6bcd00146779")
    currency1.select()



def main():
    # Activo la funcion que inicializa el driver
    driver = inicializarDriver()
    # Indico el sitio que probare 
    driver.get("http://127.0.0.1:5000/")
    driver = login(driver)

if __name__ == '__main__':
    main()