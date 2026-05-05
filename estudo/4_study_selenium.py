from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()

driver.get("https://www.youtube.com")

time.sleep(3)

# pesquisar
pesquisa = driver.find_element(By.NAME, "search_query")
pesquisa.send_keys("hamburguer artesanal")
pesquisa.send_keys(Keys.ENTER)

time.sleep(3)

videos = []

# scroll + coleta
while len(videos) < 50:
    elementos = driver.find_elements(By.CSS_SELECTOR, "ytd-video-renderer")

    for el in elementos:
        try:
            titulo = el.find_element(By.ID, "video-title").text
            
            # canal (forma mais confiável)
            canal = el.find_element(By.CSS_SELECTOR, "ytd-channel-name a").text
            
            # views (primeiro span geralmente é views)
            views = el.find_elements(By.CSS_SELECTOR, "#metadata-line span")[0].text

            if titulo not in [v["titulo"] for v in videos]:
                videos.append({
                    "titulo": titulo,
                    "canal": canal,
                    "views": views
                })

        except:
            pass

        if len(videos) >= 50:
            break

    # rolar a página
    driver.execute_script("window.scrollTo(0, document.documentElement.scrollHeight);")
    time.sleep(2)

# mostrar resultados
for v in videos:
    print(v)

print(f"\nTotal coletado: {len(videos)}")

input("Pressione ENTER para fechar...")

