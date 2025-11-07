from __future__ import annotations
from typing import Dict, Any, Optional, List
from lib.jsondb import read_json, write_json
from lib.qfile import pop_reserva
from services.ids import next_reserva_id

VIAGENS_PATH = "data/viagens.json"
RESERVAS_PATH = "data/reservas.json"

def _carregar_viagem(destino: str, datahora: str) -> tuple[Dict[str, Any], Dict[str, Any] | None]:
    viagens = read_json(VIAGENS_PATH, {})
    if destino not in viagens:
        return viagens, None
    viagem = next((v for v in viagens[destino] if v["datahora"] == datahora), None)
    return viagens, viagem

def _salvar_viagens(viagens: Dict[str, Any]) -> None:
    write_json(VIAGENS_PATH, viagens)

def _salvar_reserva(item: Dict[str, Any]) -> None:
    db = read_json(RESERVAS_PATH, {"_seq": 0, "itens": {}})
    db["itens"][item["reserva_id"]] = item
    write_json(RESERVAS_PATH, db)

def processar_um() -> Optional[Dict[str, Any]]:
    """Simula a Lambda consumidora: retira da fila e confirma se houver assento."""
    pedido = pop_reserva()
    if not pedido:
        return None

    viagens, viagem = _carregar_viagem(pedido["destino"], pedido["datahora"])
    if not viagem:
        return {"status": "FALHA", "motivo": "Destino/datahora inexistente", "pedido": pedido}

    total = int(viagem["total_assentos"])
    reservas_atual: List[str] = viagem.get("reservas", [])
    if len(reservas_atual) >= total:
        return {"status": "LOTADO", "motivo": "Sem assentos disponíveis", "pedido": pedido}

    reserva_id = next_reserva_id()
    item = {
        "reserva_id": reserva_id,
        "nome": pedido["nome"],
        "cpf": pedido["cpf"],
        "destino": pedido["destino"],
        "datahora": pedido["datahora"],
        "valor": float(pedido["valor"]),
        "status": "CONFIRMADA",
    }

    # Persiste em reservas.json
    _salvar_reserva(item)

    # Atualiza a viagem (ocupa assento)
    reservas_atual.append(reserva_id)
    viagem["reservas"] = reservas_atual
    _salvar_viagens(viagens)

    return {
        "status": "CONFIRMADA",
        "reserva": item,
        "assentos_ocupados": len(reservas_atual),
        "assentos_total": total,
    }

def processar_todos() -> list[dict]:
    resultados = []
    while True:
        r = processar_um()
        if r is None:
            break
        resultados.append(r)
    return resultados

# Handler estilo AWS (opcional)
def lambda_handler(_event=None, _ctx=None):
    return processar_um()
