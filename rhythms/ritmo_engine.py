import json

def carregar_ritmos():
    with open("rhythms/world_rhythms.json") as f:
        return json.load(f)

def selecionar_ritmo(nome):
    ritmos = carregar_ritmos()
    return ritmos.get(nome, 120)
