# 🚌 Sistema Simples de Reserva de Assentos de Ônibus

Um projeto didático em **Python puro**, desenvolvido para simular o funcionamento básico de um **sistema de reservas de passagens** utilizando **arquitetura baseada em filas e funções Lambda** (simuladas).  

O foco é a **simplicidade, organização e clareza do fluxo**, sem uso de bibliotecas externas ou bancos de dados reais — apenas arquivos **JSON** para armazenar as informações.

---

## ⚙️ Objetivo

O sistema simula o processo de **reserva de assentos** em viagens de ônibus, garantindo que:
- os pedidos sejam processados em **fila**, evitando sobrecarga;
- o número de assentos seja respeitado;
- todas as informações fiquem registradas em arquivos JSON.

---

## 🧱 Estrutura do Projeto

```plaintext
reserva-onibus-simples/
├─ data/                  
│  ├─ viagens.json         ← Viagens disponíveis (por destino e data/hora)
│  ├─ reservas.json        ← Reservas confirmadas
│  └─ filas.json           ← Fila de pedidos pendentes
│
├─ lib/
│  ├─ jsondb.py            ← Leitura e gravação dos arquivos JSON
│  └─ qfile.py             ← Implementa a fila (push/pop)
│
├─ services/
│  ├─ lambda_submeter.py   ← λ 1: Enfileira pedidos de reserva
│  └─ lambda_processar.py  ← λ 2: Processa fila e confirma reservas
│
├─ scripts/
│  ├─ reset.py             ← Reseta os dados (base inicial)
│  └─ simular.py           ← Executa a simulação completa
│
└─ README.md               ← Este arquivo


🔁 Fluxo do Sistema
Cliente → λ_submeterPedido → Fila JSON → λ_processarReserva → JSONs de dados

Explicação do fluxo:

O cliente envia um pedido de reserva (nome, CPF, destino, data/hora, valor).

A Lambda 1 (Submeter Pedido) valida os dados e adiciona à fila (data/filas.json).

A Lambda 2 (Processar Fila) lê os itens da fila:

verifica se há assentos disponíveis;

grava a reserva em data/reservas.json;

atualiza os assentos ocupados em data/viagens.json.

🚀 Como Executar
1️⃣ Preparar a base de dados
py -3 -m scripts.reset


ou

python3 -m scripts.reset

2️⃣ Executar a simulação completa
py -3 -m scripts.simular


ou

python3 -m scripts.simular

📂 Estrutura dos Arquivos JSON
data/viagens.json
{
  "Vitoria": [
    {"datahora": "2025-11-22T08:00", "total_assentos": 2, "reservas": []}
  ],
  "Rio de Janeiro": [
    {"datahora": "2025-11-22T07:15", "total_assentos": 2, "reservas": []}
  ]
}

data/reservas.json
{
  "_seq": 2,
  "itens": {
    "rs-0001": { "nome": "Ana", "destino": "Vitoria", "status": "CONFIRMADA" }
  }
}

data/filas.json
{
  "reservas": []
}

🧩 Diagrama do Fluxo
[Cliente]
   ↓ (solicitação)
[Gateway Simulado]
   ↓ (push)
[λ Submeter Pedido]
   ↓ (push)
[Fila JSON → data/filas.json]
   ↓ (pop)
[λ Processar Fila]
   ├─ valida destino e assentos
   ├─ grava em data/reservas.json
   └─ atualiza data/viagens.json

