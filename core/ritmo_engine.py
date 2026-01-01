def selecionar_ritmo(nome):
    ritmos = {
        "pop": 120,
        "rock": 110,
        "samba": 96,
        "jazz": 90,
        "eletronico": 128
    }
    return ritmos.get(nome, 120)
