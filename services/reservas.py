from __future__ import annotations
from typing import Dict, Any
from datetime import datetime
from lib.jsondb import read_json, write_json
from lib.qfile import push_reserva, pop_reserva, peek_len
from services.ids import next_reserva_id

VIAGENS_PATH = "data/viagens.json"
RESERVAS_PATH = "data/reservas.json"

# ---------- Validações básicas ----------
def _cpf_ok(cpf: str) -> bool:
    cpf_digits = "".join([c for c in cpf if c.isdigit()])
    return len(cpf_digits) == 11

def _iso(dt_str: str) -> str:
    # normaliza "2025-11-22 14:30" -> "2025-11-22T14:30"
    return dt_str.replace(" ", "T")

# ---------- Operações públicas ----------
def enviar_pedido(nome: str, cpf: str, destino: str, datahora: str, valor: float) -> Dict[str, Any]:
    """Produtor: valida dados mínimos e envia para a fila."""
    if not nome.strip():
        raise ValueError("Nome obrigatório")
    if not _cpf_ok(cpf):
        raise ValueError("CPF deve ter 11 dígitos (apenas números)")
    if valor <= 0:
        raise ValueError("Valor deve ser positivo")
    payload = {
        "nome": nome.strip(),
        "cpf": "".join([c for c in cpf if c.isdigit()]),
        "destino": destino.strip(),
        "datahora": _iso(datahora),
        "valor": float(valor),
        "ts_enfileirado": datetime.utcnow().isoformat(timespec="seconds") + "Z"
    }
    push_reserva(payload)
    return {"status": "ENFILEIRADO", "na_fila": peek_len(), "pedido": payload}

def processar_um() -> Dict[str, Any] | None:
    """Consumidor (worker): pega 1 da fila e tenta reservar assento."""
    pedido = pop_reserva()
    if not pedido:
        return None

    viagens = read_json(VIAGENS_PATH, {})  # {"Destino": [ { "datahora": "...", "total_assentos": 40, "reservas": [] }, ... ]}
    destino = pedido["destino"]
    datahora = pedido["datahora"]

    if destino not in viagens:
        return {"status": "FALHA", "motivo": f"Destino '{destino}' não existe", "pedido": pedido}

    # procura a viagem exata (mesma data/hora)
    viagem = next((v for v in viagens[destino] if v["datahora"] == datahora), None)
    if not viagem:
        return {"status": "FALHA", "motivo": "Viagem inexistente para data/hora", "pedido": pedido}

    # checa disponibilidade
    reservas_atual = viagem.get("reservas", [])
    total = int(viagem["total_assentos"])
    if len(reservas_atual) >= total:
        return {"status": "LOTADO", "motivo": "Sem assentos disponíveis", "pedido": pedido}

    # confirma
    reserva_id = next_reserva_id()
    item = {
        "reserva_id": reserva_id,
        "nome": pedido["nome"],
        "cpf": pedido["cpf"],
        "destino": destino,
        "datahora": datahora,
        "valor": pedido["valor"],
        "status": "CONFIRMADA"
    }

    # salva em reservas.json
    reservas_db = read_json(RESERVAS_PATH, {"_seq": 0, "itens": {}})
    reservas_db["itens"][reserva_id] = item
    write_json(RESERVAS_PATH, reservas_db)

    # associa na viagem
    reservas_atual.append(reserva_id)
    viagem["reservas"] = reservas_atual
    write_json(VIAGENS_PATH, viagens)

    return {"status": "CONFIRMADA", "reserva": item, "assentos_ocupados": len(reservas_atual), "assentos_total": total}

def processar_todos() -> list[dict]:
    """Processa toda a fila até esvaziar."""
    resultados = []
    while True:
        r = processar_um()
        if r is None:
            break
        resultados.append(r)
    return resultados
