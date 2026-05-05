#Use o comando cd (change directory):
# cd C:\dev\automacao_bot

# #verificar se entrou
# pwd

# Deve aparecer:

# C:\dev\automacao_bot

# venv\Scripts\activate


#o uso de WebDriverWait

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

driver.get("https://www.wikipedia.org")

campo_busca = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "searchInput"))
)

campo_busca.send_keys("Python")


# Esperar até 10 segundos
# WebDriverWait(driver, 10)

# Significa:

# espere no máximo 10 segundos


# Condição esperada
# EC.presence_of_element_located

# Significa:

# espere até o elemento existir na página


# Elemento que queremos
# (By.ID, "searchInput")

# Ou seja:

# espere até encontrar o elemento com id = searchInput