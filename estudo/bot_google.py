
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time


# # iniciar navegador
# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# # abrir google
# driver.get("https://www.google.com")

# time.sleep(2)

# # encontrar campo de busca
# campo = driver.find_element(By.NAME, "q")

# # digitar
# campo.send_keys("Python Selenium automação")

# # apertar enter
# campo.send_keys(Keys.RETURN)

# time.sleep(5)

# driver.quit()

driver = webdriver.Chrome()

driver.get("https://www.wikipedia.org")

time.sleep(2)

botao = driver.find_element(By.ID, "js-link-box-en")

botao.click()

time.sleep(5)

driver.quit()