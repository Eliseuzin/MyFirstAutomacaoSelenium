from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time

#importar biblioteca para pular anuncio
from selenium.common.exceptions import TimeoutException

#options é para evitar que o site detecte que estamos usando automação,
# o que pode impedir que o site funcione corretamente ou bloqueie o acesso.
options = Options()
options.add_argument("--disable-blink-features=AutomationControlled")

abrir_chrome = webdriver.Chrome(options=options)

time.sleep(2)

abrir_chrome.get("https://www.google.com/")

campo_pesquisa = WebDriverWait(abrir_chrome, 10).until(
    EC.presence_of_element_located((By.NAME, "q"))
)

time.sleep(3)

campo_pesquisa.send_keys("youtube.com")

time.sleep(2)

campo_pesquisa.send_keys(Keys.ENTER)

resultado = WebDriverWait(abrir_chrome, 10).until(
    EC.presence_of_element_located((By.TAG_NAME, "h3"))
)
resultado.click()

time.sleep(1)

#fazer uma pesquisa no youtube

result_youtube = WebDriverWait(abrir_chrome, 10). until(
    EC.presence_of_element_located((By.NAME, "search_query"))
)
#digitar pesquisa
result_youtube.send_keys("Python")

#pesquisar pesquisa
result_youtube.send_keys(Keys.RETURN)

#agora, iremos click no primeiro video

videos= WebDriverWait(abrir_chrome, 10). until(
    EC.presence_of_element_located((By.ID, "video-title"))
)

#click no primeiro video
videos.click()
#ytp-skip-ad-button__icon, ytp-skip-ad-button__text
#agora, iremos pular anuncio caso apareça.
#1-import biblbioteca
#from selenium.common.execeptions import timeoutexception

try:
    pular_anuncio = WebDriverWait(abrir_chrome, 10).until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, ".ytp-skip-ad-button__icon, .ytp-skip-ad-button__text")
        )
    )

from selenium.common.exceptions import TimeoutException
import time

print("Tentando pular anúncio...")

for i in range(15):
    try:
        pular_anuncio = abrir_chrome.find_element(
            By.CSS_SELECTOR, ".ytp-skip-ad-button__icon, .ytp-skip-ad-button__text"
        )

        # verifica se está visível E habilitado
        if pular_anuncio.is_displayed() and pular_anuncio.is_enabled():
            
            # scroll até o botão (importante às vezes)
            abrir_chrome.execute_script("arguments[0].scrollIntoView();", pular_anuncio)

            time.sleep(0.5)

            # clique forçado
            abrir_chrome.execute_script("arguments[0].click();", pular_anuncio)

            print("Anúncio pulado com sucesso!")
            break

    except:
        pass

    time.sleep(1)

else:
    print("Não foi possível pular (anúncio não pulável ou bloqueado)")



input("Pressione ENTER para fechar...")

abrir_chrome.quit()