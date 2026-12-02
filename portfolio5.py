# Consultor de Endereços (API ViaCEP) e Simulador de Frete
import requests
import csv
import os

def calcular_frete(uf):
    if uf == "BA":
        return 15.00
    elif uf in ["SE", "AL", "PE", "PB", "RN", "CE", "PI", "MA"]:
        return 22.00
    elif uf in ["SP", "RJ", "MG", "ES"]:
        return 28.00
    else:
        return 35.00

def salvar_na_planilha(dados_linha):
    arquivo_existe = os.path.isfile("historico_ceps.csv")
    with open("historico_ceps.csv", mode="a", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo, delimiter=";")
        if not arquivo_existe:
            escritor.writerow(["CEP", "Logradouro", "Bairro", "Cidade", "UF", "Frete Estimado"])
        escritor.writerow(dados_linha)

def consultar_cep(cep):
    cep_limpo = cep.replace("-", "").replace(".", "").strip()

    if len(cep_limpo) != 8 or not cep_limpo.isdigit():
        print("❌ CEP inválido! Digite exatamente 8 números.\n")
        return

    # Cabeçalho para evitar bloqueio da API
    cabecalho = {"User-Agent": "Mozilla/5.0"}

    try:
        # Tenta primeiro na BrasilAPI (muito estável)
        url = f"https://brasilapi.com.br/api/cep/v1/{cep_limpo}"
        resposta = requests.get(url, headers=cabecalho, timeout=10)

        if resposta.status_code == 404:
            print("❌ CEP não encontrado.\n")
            return

        dados = resposta.json()
        uf = dados.get("state")
        frete = calcular_frete(uf)
        logradouro = dados.get("street") or "Centro / Não informado"
        bairro = dados.get("neighborhood") or "Centro / Não informado"
        cidade = dados.get("city")

        print("\n✅ Endereço encontrado:")
        print(f"Rua:    {logradouro}")
        print(f"Bairro: {bairro}")
        print(f"Cidade: {cidade} - {uf}")
        print(f"🚚 Frete estimado para {uf}: R$ {frete:.2f}\n")

        salvar_na_planilha([cep_limpo, logradouro, bairro, cidade, uf, f"R$ {frete:.2f}"])
        print("💾 Consulta salva em 'historico_ceps.csv'!\n")

    except Exception as erro:
        print(f"Erro ao conectar com a API: {erro}\n")

while True:
    cep_usuario = input("Digite um CEP para consultar (ou 'sair'): ")
    if cep_usuario.lower() == "sair":
        break
    consultar_cep(cep_usuario)


