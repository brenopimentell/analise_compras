import pandas as pd

# Caminho do arquivo original
caminho = 'dados_originais/compras.xlsx'

# Ler a planilha
df = pd.read_excel(caminho)

# Mostrar as primeiras linhas
print(df.head())

# Salvar o arquivo limpo
df.to_excel('dados_limpos/compras_limpos.xlsx', index=False)
print("✅ Arquivo limpo salvo com sucesso!")
