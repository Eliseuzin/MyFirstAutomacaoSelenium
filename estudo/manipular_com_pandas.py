#apenas um teste rápido compandas.

import pandas as pd
import matplotlib.pyplot as plt

# criar dataframe
df = pd.DataFrame(videos)

# salvar csv
df.to_csv("youtube_videos.csv", index=False, encoding="utf-8")

print(df.head())


#converter as visualizaçoes para números

def limpar_views(texto):
    texto = texto.lower()

    if "mil" in texto:
        numero = float(texto.split()[0].replace(",", "."))
        return int(numero * 1000)

    elif "mi" in texto:
        numero = float(texto.split()[0].replace(",", "."))
        return int(numero * 1000000)

    else:
        return 0

df["views_num"] = df["views"].apply(limpar_views)

#monstrar gráfico

# pegar top 10
top10 = df.sort_values("views_num", ascending=False).head(10)

plt.figure(figsize=(12,6))

plt.bar(top10["titulo"], top10["views_num"])

plt.xticks(rotation=90)

plt.xlabel("Vídeos")
plt.ylabel("Views")
plt.title("Top 10 vídeos mais vistos")

plt.tight_layout()

plt.show()