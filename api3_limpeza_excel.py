import time
import requests
import pandas as pd

# Passo 1: Criando uma planilha "suja" no Excel (simulando um arquivo que você recebeu por e-mail)
df_sujo = pd.DataFrame({
    "cliente_interno": ["Cliente A", "Cliente B", "Cliente C"],
    "cnpj_baguncado": [
        "00.000.000/0001-91",    # Com pontuação
        " 33.000.167/0001-01 ",  # Com espaços e pontuação
        "191"                    # Simulando o Excel quando comeu os zeros à esquerda!
    ]
})
df_sujo.to_excel("planilha_clientes_suja.xlsx", index=False)
print("1. Planilha 'planilha_clientes_suja.xlsx' criada!\n")

# Passo 2: Lendo o arquivo Excel real (forçando dtype=str para o Pandas não cortar zeros!)
df_lido = pd.read_excel("planilha_clientes_suja.xlsx", dtype={"cnpj_baguncado": str})

# Passo 3: Faxina automática na coluna de CNPJ!
df_lido["cnpj_limpo"] = (
    df_lido["cnpj_baguncado"]
    .astype(str)
    .str.replace(r"\D", "", regex=True)  # Remove pontos, traços, barras e espaços
    .str.zfill(14)                       # Completa com zeros à esquerda até ter 14 dígitos
)

print("2. Veja como ficou a limpeza antes de ir para a API:")
print(df_lido)
print("\n" + "="*45 + "\n")

# Passo 4: Consultando os CNPJs já limpos na OpenCNPJ!
servidor = "api.opencnpj.org"
razoes_sociais = []
situacoes = []

for cnpj in df_lido["cnpj_limpo"]:
    print(f"Consultando {cnpj}...")
    url = "https://" + servidor + "/" + cnpj
    resp = requests.get(url)

    if resp.status_code == 200:
        dados = resp.json()
        razoes_sociais.append(dados.get("razao_social"))
        situacoes.append(dados.get("situacao_cadastral"))
    else:
        razoes_sociais.append("Não encontrado")
        situacoes.append("Erro")

    time.sleep(1)

# Adicionando as colunas novas direto na tabela original e salvando o Excel final!
df_lido["razao_social"] = razoes_sociais
df_lido["situacao"] = situacoes
df_lido.to_excel("planilha_clientes_limpa_e_enriquecida.xlsx", index=False)

print("\n3. RESULTADO FINAL SALVO NO EXCEL:")
print(df_lido)
