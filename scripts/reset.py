from __future__ import annotations
from lib.jsondb import write_json

# Viagens separadas por destino (cada destino tem suas viagens)
VIAGENS = {
    "Vitoria": [
        {"datahora": "2025-11-22T08:00", "total_assentos": 2, "reservas": []},
        {"datahora": "2025-11-22T18:30", "total_assentos": 3, "reservas": []}
    ],
    "Rio de Janeiro": [
        {"datahora": "2025-11-22T07:15", "total_assentos": 2, "reservas": []}
    ],
    "Sao Paulo": [
        {"datahora": "2025-11-23T06:00", "total_assentos": 1, "reservas": []}
    ]
}

def main():
    write_json("data/viagens.json", VIAGENS)
    write_json("data/reservas.json", {"_seq": 0, "itens": {}})
    write_json("data/filas.json", {"reservas": []})
    print("✅ Base recriada em data/*.json")

if __name__ == "__main__":
    main()
