import json, os
from core.models import Knobs

_MEM = ".mem"
os.makedirs(_MEM, exist_ok=True)

def _path(name):
    return os.path.join(_MEM, name)

def save_json(name, data):
    open(_path(name), "w").write(json.dumps(data,indent=2))

def load_json(name):
    try:
        return json.load(open(_path(name)))
    except FileNotFoundError:
        return None

def save_knobs(knobs: Knobs):
    save_json("knobs.json", knobs.model_dump())

def load_knobs() -> Knobs:
    data = load_json("knobs.json")
    return Knobs(**data) if data else Knobs()

    