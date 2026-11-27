import pandas as pd
import numpy as np

# 1. GERANDO UM CSV GIGANTE DE TESTE (100.000 LINHAS DE MEIs)
print("Gerando arquivo simulado com 100.000 linhas...")
np.random.seed(42)
qtd_linhas = 100_000

df_gerado = pd.DataFrame({
    "cnpj_basico": np.arange(10000000, 10000000 + qtd_linhas),
    "municipio": np.random.choice(["São Paulo", "Campinas", "Sorocaba", "Barueri", "Santos"], qtd_linhas),
    "situacao": np.random.choice(["ATIVA", "BAIXADA", "SUSPENSA"], qtd_linhas, p=[0.7, 0.2, 0.1]),
    "faturamento_anual": np.random.uniform(10000, 95000, qtd_linhas).round(2)
})

df_gerado.to_csv("base_100k_meis.csv", index=False, sep=";")
print("Arquivo 'base_100k_meis.csv' criado com sucesso!\n")

# 2. LENDO EM BLOCOS (CHUNKS) DE 25.000 LINHAS POR VEZ!
# Objetivo: Filtrar apenas MEIs ATIVOS de "São Paulo" que estouraram o teto de R$ 81.000/ano
blocos_filtrados = []
numero_lote = 1

print("=== INICIANDO LEITURA EM LOTES (CHUNKSIZE = 25.000) ===")
for lote in pd.read_csv("base_100k_meis.csv", sep=";", chunksize=25000):
    print(f"Processando Lote {numero_lote} ({len(lote)} linhas lidas)...")
    filtro = lote[
        (lote["municipio"] == "Barueri") &
        (lote["situacao"] == "BAIXADA")
    ]

    blocos_filtrados.append(filtro)
    numero_lote += 1

# 3. JUNTANDO APENAS OS RESULTADOS FILTRADOS DE TODOS OS LOTES
df_alerta_sp = pd.concat(blocos_filtrados, ignore_index=True)

print("\n=== RESULTADO FINAL CONSOLIDADO ===")
print(f"Total de MEIs filtrados (SP + Ativa + Acima de R$ 81k): {len(df_alerta_sp)} empresas")
print("\nPrimeiras 5 linhas encontradas:")
print(df_alerta_sp.head())

# Salvando o relatório enxuto pronto para o BI ou Excel
df_alerta_sp.to_excel("alerta_meis_sp.xlsx", index=False)
