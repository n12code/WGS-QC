import sys
import yaml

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

with open(sys.argv[1], "r", encoding="utf-8") as f:
    parsed = yaml.safe_load(f) or {}

with open(sys.argv[2], "w") as f:
    for k, v in flatten(parsed).items():
        safe_v = v.replace('"', '\\"')
        f.write(f'{k} := "{safe_v}"\n')