# -------------------------------
# CODECRAFT_DS_01 - Population Visualizationpip
# -------------------------------

import pandas as pd
import matplotlib.pyplot as plt
import requests
import io
import os
os.makedirs('outputs', exist_ok=True)

url = "https://api.worldbank.org/v2/en/indicator/SP.POP.TOTL?downloadformat=csv"


response = requests.get(url)
z = pd.read_csv(io.BytesIO(response.content))


data_url = "https://raw.githubusercontent.com/datasets/population/master/data/population.csv"


df = pd.read_csv(data_url)


df_2022 = df[df['Year'] == 2022]


top10 = df_2022.sort_values(by='Value', ascending=False).head(10)

plt.figure(figsize=(10, 10))
plt.bar(top10['Country Name'], top10['Value'], color='#C8A2C8')
plt.title("Top 10 Most Populated Countries (2022)")
plt.xlabel("Country")
plt.ylabel("Population")
plt.xticks(rotation=90, ha='right')
plt.tight_layout()


plt.savefig('outputs/population_bar_chart.png')
plt.show()
