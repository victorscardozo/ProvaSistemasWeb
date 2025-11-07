from __future__ import annotations
import json, os
from typing import Any

def ensure_dir(path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)

def read_json(path: str, default: Any) -> Any:
    ensure_dir(path)
    if not os.path.exists(path):
        write_json(path, default)
        return default
    with open(path, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            # se o arquivo estiver vazio/corrompido, recomeça com default
            write_json(path, default)
            return default

def write_json(path: str, data: Any) -> None:
    ensure_dir(path)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(tmp, path)
