import requests
import pandas as pd
import time

pd.set_option('display.max_columns', None)

anos = range(2018, 2024) 
variaveis = [37, 498, 513, 517, 525, 543, 6575]

dfs = []

for ano in anos:
    for var in variaveis:
        url = f"https://apisidra.ibge.gov.br/values/t/5938/n6/all/v/{var}/p/{ano}"
        
        data = requests.get(url).json()
        df = pd.DataFrame(data)

        # Header
        df.columns = df.iloc[0]
        df = df.iloc[1:].reset_index(drop=True)

        # Controle de ingestão
        df["data_ingestao"] = pd.Timestamp.now()
        df["fonte"] = "SIDRA_5938"

        dfs.append(df)

# Unifica tudo
df_final = pd.concat(dfs, ignore_index=True)

# Salva em formato parquet
df_final.to_parquet("./data/bronze/ibge_pib_municipios.parquet", index=False)