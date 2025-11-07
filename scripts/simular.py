from __future__ import annotations
from services.reservas import enviar_pedido, processar_todos
from lib.jsondb import read_json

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
    print("🚌 INICIANDO SIMULAÇÃO DE RESERVAS")
    linha()

    # 1) Enfileira 4 pedidos (uma das viagens tem apenas 2 assentos para demonstrar lotação)
    pedidos = [
        dict(nome="Ana Silva",   cpf="11122233344", destino="Vitoria", datahora="2025-11-22 08:00", valor=79.9),
        dict(nome="Bruno Souza", cpf="22233344455", destino="Vitoria", datahora="2025-11-22 08:00", valor=79.9),
        dict(nome="Carla Dias",  cpf="33344455566", destino="Vitoria", datahora="2025-11-22 08:00", valor=79.9),  # vai lotar
        dict(nome="Diego Lima",  cpf="44455566677", destino="Rio de Janeiro", datahora="2025-11-22 07:15", valor=129.0),
    ]

    for p in pedidos:
        r = enviar_pedido(**p)
        print("📨 Pedido enfileirado:", r["pedido"]["nome"], "→ fila agora:", r["na_fila"])

    linha()
    print("⚙️ Processando fila...")
    resultados = processar_todos()
    for r in resultados:
        print(" →", r)

    linha()
    mostrar_estado()
    print("\n✅ Simulação finalizada")

if __name__ == "__main__":
    main()
