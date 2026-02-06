import sqlite3
import pandas as pd

conn = sqlite3.connect('database/ibge_dados.db')

# Uma consulta SQL real
query = "SELECT Estado, Populacao FROM populacao_ibge WHERE Populacao > 5000000 ORDER BY Populacao DESC"

df_filtrado = pd.read_sql(query, conn)

print("--- Estados com mais de 5 milhões de habitantes ---")
print(df_filtrado)

conn.close()