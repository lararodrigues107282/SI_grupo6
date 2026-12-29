import random

def limites_normais(idade):
    """Devolve (FC mín, FC máx, FR mín, FR máx) para a idade."""
    if idade <= 2:
        return 100, 140, 24, 40
    if idade <= 5:
        return 80, 120, 22, 34
    if idade <= 11:
        return 75, 118, 18, 30
    return 60, 100, 12, 20

def gerar_sinais(idade):
    fc_min, fc_max, fr_min, fr_max = limites_normais(idade)
    perfil = random.choices(["ligeiro", "urgente", "muito_urgente", "emergencia"],
                        weights=[50, 25, 15, 10])[0]

    if perfil == "ligeiro":
        spo2, dor, temp = (96, 100), (1, 3), (36.0, 37.5)
        fc, fr = (fc_min, fc_max), (fr_min, fr_max)
    elif perfil == "urgente":
        spo2, dor, temp = (92, 95), (4, 7), (38.0, 39.4)
        fc = (fc_max * 1.05, fc_max * 1.20)
        fr = (fr_max * 1.05, fr_max * 1.25)
    elif perfil == "muito_urgente":
        spo2, dor, temp = (90, 91), (7, 9), (39.0, 40.0)
        fc = (fc_max * 1.20, fc_max * 1.28)
        fr = (fr_max * 1.25, fr_max * 1.35)
    else:
        spo2, dor, temp = (80, 89), (7, 10), (39.5, 41.0)
        fc = (fc_max * 1.30, fc_max * 1.60)
        fr = (fr_max * 1.40, fr_max * 1.80)

    def sortear(intervalo):
        return random.randint(round(intervalo[0]), round(intervalo[1]))

    return {
        "SPO2": sortear(spo2),
        "dor": sortear(dor),
        "Temperatura": round(random.uniform(*temp), 1),
        "FreqCardiaca": sortear(fc),
        "FreqRespiratoria": sortear(fr),
    }