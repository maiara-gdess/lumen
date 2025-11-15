import requests
import time

URL = "http://127.0.0.1:8000/recognize/"
IMAGEM = "garrafa.jpg"  # coloque o nome de uma imagem real da pasta

# Quantidade de testes que você quer fazer
NUM_TESTES = 20

inicio = time.time()
sucesso = 0

for i in range(NUM_TESTES):
    with open(IMAGEM, "rb") as f:
        files = {"file": (IMAGEM, f, "image/jpeg")}
        resposta = requests.post(URL, files=files)
        if resposta.status_code == 200:
            sucesso += 1
        print(f"Requisição {i+1}: {resposta.status_code}")

fim = time.time()
tempo_total = fim - inicio
media = tempo_total / NUM_TESTES

print("\n===== RESULTADO DO TESTE DE CARGA =====")
print(f"Total de requisições: {NUM_TESTES}")
print(f"Sucesso: {sucesso}")
print(f"Tempo total: {tempo_total:.2f} segundos")
print(f"Tempo médio por requisição: {media:.2f} segundos")

