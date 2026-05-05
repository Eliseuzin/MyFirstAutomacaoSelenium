#aprendi a chegar no youtube e coletar dados.
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException
import time

# configuração do Chrome
options = Options()
options.add_argument("--disable-blink-features=AutomationControlled")

abrir_chrome = webdriver.Chrome(options=options)

# abrir Google
abrir_chrome.get("https://www.google.com/")

# pesquisar youtube
campo_pesquisa = WebDriverWait(abrir_chrome, 10).until(
    EC.presence_of_element_located((By.NAME, "q"))
)

campo_pesquisa.send_keys("youtube.com")
campo_pesquisa.send_keys(Keys.ENTER)

# clicar no primeiro resultado
resultado = WebDriverWait(abrir_chrome, 10).until(
    EC.element_to_be_clickable((By.TAG_NAME, "h3"))
)
resultado.click()

# esperar carregar o YouTube
campo_youtube = WebDriverWait(abrir_chrome, 10).until(
    EC.presence_of_element_located((By.NAME, "search_query"))
)

# pesquisar no YouTube
campo_youtube.send_keys("hamburguer artesanal")
campo_youtube.send_keys(Keys.ENTER)

# clicar no primeiro vídeo
primeiro_video = WebDriverWait(abrir_chrome, 10).until(
    EC.element_to_be_clickable((By.ID, "video-title"))
)
primeiro_video.click()


#tentando pular anúncio
print("Tentando pular anúncio...")

try:
    botao = WebDriverWait(abrir_chrome, 5).until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, ".ytp-ad-skip-button, .ytp-ad-skip-button-modern")
        )
    )
    abrir_chrome.execute_script("arguments[0].click();", botao)
    print("Anúncio pulado")
except:
    print("Sem botão de pular ou anúncio não pulável")

print("Aguardando vídeo/anúncio...")
time.sleep(6)

# título do vídeo
titulo = WebDriverWait(abrir_chrome, 15).until(
    EC.presence_of_element_located((By.CSS_SELECTOR, "h1.ytd-watch-metadata"))
).text

print("Título:", titulo)

# evitar fechar direto
input("Pressione ENTER para fechar...")