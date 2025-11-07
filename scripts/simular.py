from __future__ import annotations
from lib.jsondb import read_json
from services.lambda_submeter import enviar_pedido      # λ #1
from services.lambda_processar import processar_todos   # λ #2

def linha():
    print("-" * 60)

def mostrar_estado():
    print("\n📊 ESTADO FINAL DOS DADOS:")
    print("╔ Viagens (data/viagens.json)")
    print(read_json("data/viagens.json", {}))
    print("\n╔ Reservas (data/reservas.json)")
    print(read_json("data/reservas.json", {"_seq": 0, "itens": {}}))
    print("\n╔ Fila (data/filas.json)")
    print(read_json("data/filas.json", {"reservas": []}))

def main():
    print("🚌 SIMULAÇÃO COM 2 LAMBDAS (produtor + consumidor)")
    linha()

    pedidos = [
        dict(nome="Ana Silva",   cpf="11122233344", destino="Vitoria",       datahora="2025-11-22 08:00", valor=79.9),
        dict(nome="Bruno Souza", cpf="22233344455", destino="Vitoria",       datahora="2025-11-22 08:00", valor=79.9),
        dict(nome="Carla Dias",  cpf="33344455566", destino="Vitoria",       datahora="2025-11-22 08:00", valor=79.9),  # deve lotar
        dict(nome="Diego Lima",  cpf="44455566677", destino="Rio de Janeiro",datahora="2025-11-22 07:15", valor=129.0),
    ]

    print("📥 Enfileirando pedidos (λ_submeter)...")
    for p in pedidos:
        r = enviar_pedido(**p)
        print(" →", r["pedido"]["nome"], "| fila:", r["na_fila"])

    linha()
    print("⚙️ Processando fila (λ_processar)...")
    for r in processar_todos():
        print(" →", r)

    linha()
    mostrar_estado()
    print("\n✅ Fim")

if __name__ == "__main__":
    main()
