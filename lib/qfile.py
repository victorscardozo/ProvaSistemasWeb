from __future__ import annotations
from typing import Any, Dict, List, Optional
from lib.jsondb import read_json, write_json

QUEUE_PATH = "data/filas.json"

def _load_queue() -> Dict[str, List[dict]]:
    return read_json(QUEUE_PATH, {"reservas": []})

def push_reserva(item: dict) -> None:
    q = _load_queue()
    q["reservas"].append(item)
    write_json(QUEUE_PATH, q)

def pop_reserva() -> Optional[dict]:
    q = _load_queue()
    if not q["reservas"]:
        return None
    item = q["reservas"].pop(0)  # FIFO
    write_json(QUEUE_PATH, q)
    return item

def peek_len() -> int:
    return len(_load_queue()["reservas"])
