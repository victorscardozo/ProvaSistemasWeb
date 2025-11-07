from __future__ import annotations
from lib.jsondb import read_json, write_json

SEQ_PATH = "data/reservas.json"

def next_reserva_id() -> str:
    db = read_json(SEQ_PATH, {"_seq": 0, "itens": {}})
    db["_seq"] += 1
    rid = f"rs-{db['_seq']:04d}"
    write_json(SEQ_PATH, db)
    return rid
