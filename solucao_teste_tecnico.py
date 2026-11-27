import pandas as pd

# 1. Leitura dos CSVs (atenção ao sep=";")
df_pedidos = pd.read_csv("pedidos_sujos.csv", sep=";")
df_filiais = pd.read_csv("cadastro_filiais.csv", sep=";")

# Filtrando apenas os pedidos com status "Entregue" (.copy() evita avisos do Pandas)
df_pedidos = df_pedidos[df_pedidos["status"] == "Entregue"].copy()

# 2. Convertendo data_pedido para data real e descartando as inválidas (NaT)
df_pedidos["data_pedido"] = pd.to_datetime(df_pedidos["data_pedido"], dayfirst=True, errors="coerce")
df_pedidos = df_pedidos[df_pedidos["data_pedido"].notna()].copy()

# Criando a coluna com o número do mês
df_pedidos["mes_pedido"] = df_pedidos["data_pedido"].dt.month

print("=== TESTE DA PRIMEIRA METADE ===")
print(df_pedidos)

# 3. Cruzamento (LEFT JOIN) com cadastro_filiais e tratamento de nulos
df_tratado = pd.merge(df_pedidos, df_filiais, on="cod_filial", how="left")
df_tratado["estado"] = df_tratado["estado"].fillna("Não Mapeado")
df_tratado["gerente"] = df_tratado["gerente"].fillna("Sem Gerente")

# 4. Regra de negócio: taxa operacional de 8%
df_tratado["taxa_operacional"] = df_tratado["valor_frete"] * 0.08

# 5. Agrupamento executivo por gerente (quantidade + soma do frete, ordenado do maior para o menor)
resumo_gerentes = df_tratado.groupby("gerente", as_index=False).agg(
    qtd_pedidos=("id_pedido", "count"),
    total_frete=("valor_frete", "sum")
).sort_values(by="total_frete", ascending=False)

# Salvando as 2 abas no Excel final
with pd.ExcelWriter("entrega_teste_tecnico.xlsx", engine="openpyxl") as writer:
    df_tratado.to_excel(writer, sheet_name="Pedidos_Tratados", index=False)
    resumo_gerentes.to_excel(writer, sheet_name="Resumo_Gerentes", index=False)

print("\n=== ABA 1: PEDIDOS TRATADOS ===")
print(df_tratado)

print("\n=== ABA 2: RESUMO POR GERENTE ===")
print(resumo_gerentes)
