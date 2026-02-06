import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect('database/ibge_dados.db')
# Pegamos apenas os 10 estados/regiões mais populosos
df = pd.read_sql("SELECT Estado, Populacao FROM populacao_ibge ORDER BY Populacao DESC LIMIT 10", conn)

df.plot(kind='bar', x='Estado', y='Populacao', color='skyblue')
plt.title('Top 10 - População IBGE 2025')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show() # Isso vai abrir uma janela com o gráfico!