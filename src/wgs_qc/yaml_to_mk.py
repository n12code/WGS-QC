import sys
import yaml
import os
from typing import Any

def merge(base: Any, over: Any) -> Any:
    for k, v in over.items():
        if isinstance(v, dict) and isinstance(base.get(k), dict):
            merge(base[k], v)
        else:
            base[k] = v
    return base

def flatten(data, prefix=""):
    items = {}
    if isinstance(data, dict):
        for k, v in data.items():
            key = f"{prefix}_{k}".upper() if prefix else str(k).upper()
            key = key.replace("-", "_").replace(".", "_")
            items.update(flatten(v, key))
    elif isinstance(data, list):
        items[prefix] = " ".join(str(x) for x in data)
    else:
        items[prefix] = "" if data is None else str(data)
    return items

if os.path.exists(sys.argv[1]):
    with open(sys.argv[1], "r", encoding="utf-8") as f:
        config = yaml.safe_load(f) or {}
else:
    print("Error: Default configuration file does not exist.")#logger
    sys.exit(1)

if os.path.exists("config/local.yaml"):
    with open("config/local.yaml", "r", encoding="utf-8") as f:
        merge(config, yaml.safe_load(f) or {})
else:
    print("Warning: No local configuration file.")#logger

with open(sys.argv[2], "w") as f:
    for k, v in flatten(config).items():
        safe_v = v.replace('"', '\\"')
        f.write(f"{k} := {safe_v}\n")