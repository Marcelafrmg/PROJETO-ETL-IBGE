import pandas as pd
import sqlite3
import os

# Caminhos (usando r'' para evitar erro de unicode)
caminho_entrada = r'C:\Users\Marce\OneDrive\Área de Trabalho\projeto-etl-ibge\data\raw\POP2025_20260113.xls'
caminho_db = 'database/ibge_dados.db'

def executar_etl():
    print(f"Lendo planilha: {caminho_entrada}...")
    
    # 1. Extração: Pulamos 2 linhas para o título sumir
    df = pd.read_excel(caminho_entrada, skiprows=2)

    # 2. Transformação: Limpando a bagunça
    print("Iniciando limpeza dos dados...")
    
    # Forçamos os nomes das colunas (baseado no seu print)
    df.columns = ['Estado', 'Populacao', 'Nota']
    
    # Ficamos apenas com o que interessa
    df = df[['Estado', 'Populacao']]
    
    # Removemos linhas vazias e convertemos População para número
    df = df.dropna(subset=['Estado'])
    df['Populacao'] = pd.to_numeric(df['Populacao'], errors='coerce')
    
    # Removemos notas de rodapé (linhas onde a população não é número)
    df = df.dropna(subset=['Populacao'])
    df['Populacao'] = df['Populacao'].astype(int)

    # 3. Carga: Salva substituindo o banco antigo
    print("Salvando dados limpos...")
    os.makedirs('database', exist_ok=True)
    conn = sqlite3.connect(caminho_db)
    df.to_sql('populacao_ibge', conn, if_exists='replace', index=False)
    conn.close()
    
    print("--- ETL FINALIZADO COM SUCESSO! ---")

if __name__ == "__main__":
    executar_etl()