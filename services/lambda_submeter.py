from __future__ import annotations
from datetime import datetime
from typing import Dict, Any
from lib.qfile import push_reserva, peek_len

def _cpf_ok(cpf: str) -> bool:
    cpf_digits = "".join(c for c in cpf if c.isdigit())
    return len(cpf_digits) == 11

def _iso(dt_str: str) -> str:
    return dt_str.replace(" ", "T")

def enviar_pedido(nome: str, cpf: str, destino: str, datahora: str, valor: float) -> Dict[str, Any]:
    """Simula uma Lambda de entrada: valida e coloca o pedido na fila."""
    if not nome.strip():
        raise ValueError("Nome obrigatório")
    if not _cpf_ok(cpf):
        raise ValueError("CPF deve ter 11 dígitos (apenas números)")
    if valor <= 0:
        raise ValueError("Valor deve ser positivo")

    payload = {
        "nome": nome.strip(),
        "cpf": "".join(c for c in cpf if c.isdigit()),
        "destino": destino.strip(),
        "datahora": _iso(datahora),
        "valor": float(valor),
        "ts_enfileirado": datetime.utcnow().isoformat(timespec="seconds") + "Z",
    }
    push_reserva(payload)
    return {"status": "ENFILEIRADO", "na_fila": peek_len(), "pedido": payload}

# Handler estilo AWS (opcional)
def lambda_handler(event: Dict[str, Any], _ctx=None):
    return enviar_pedido(
        nome=event["nome"],
        cpf=event["cpf"],
        destino=event["destino"],
        datahora=event["datahora"],
        valor=float(event["valor"]),
    )
