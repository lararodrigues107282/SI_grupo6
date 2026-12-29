from Classes.perfis import limites_normais

def classificar(d):
    """Devolve (cor, tempo-alvo em minutos, especialidade)."""
    _, fc_max, _, fr_max = limites_normais(d.idade)

    if d.SPO2 < 90 or d.FreqCardiaca > fc_max * 1.3 or d.FreqRespiratoria > fr_max * 1.4:
        cor, tempo = "Vermelho", 0
    elif d.SPO2 < 92 or d.dor >= 8 or d.Temperatura >= 39.5:
        cor, tempo = "Laranja", 10
    elif (d.SPO2 <= 95 or d.dor >= 5 or d.Temperatura >= 38
          or d.FreqCardiaca > fc_max or d.FreqRespiratoria > fr_max):
        cor, tempo = "Amarelo", 60
    elif d.dor >= 3 or d.Temperatura >= 37.5:
        cor, tempo = "Verde", 120
    else:
        cor, tempo = "Azul", 240

    if d.idade < 18:
        especialidade = "Pediatria"
    elif d.sintomas in ["queda", "dor no joelho", "entorse no tornozelo"]:
        especialidade = "Ortopedia"
    else:
        especialidade = "Medicina Interna"
    return cor, tempo, especialidade