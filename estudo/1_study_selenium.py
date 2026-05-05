#pip install selenium webdriver-manager

#o módulo que controla o navegador
from selenium import webdriver

#controla o processo do ChromeDriver
from selenium.webdriver.chrome.service import Service

#essa bibliote. baixa automaticamente o ChromerDriver
from webdriver_manager.chrome import ChromeDriverManager

#baixa o driver e retorna o caminho
#ChromeDriverManager

#define como encontrar os elementos nos site: By.id, by.name ...
from selenium.webdriver.common.by import By

#permite enviar teclas espécias do teclado
from selenium.webdriver.common.keys import Keys

#define tempo
import time

#first test

# driver = webdriver.Chrome()

# driver.get("https://eliseuzin.github.io/")

# time.sleep(5)

# driver.close()

driver = webdriver.Chrome()

driver.get("https://www.wikipedia.org")

time.sleep(2)

botao = driver.find_element(By.ID, "searchInput")


botao.send_keys("Python")
time.sleep(2)

botao = driver.find_element(By.CSS_SELECTOR, "button.pure-button-primary-progressive")

botao.click()

time.sleep(5)

driver.close()
