"""Configuração partilhada por todos os agentes."""


DOMINIO = "localhost"   # servidor do "spade run"
PASSWORD = "NOPASSWORD"
ESCALA = 1              # segundos reais por minuto simulado

TRIAGEM_JID = f"triagem@{DOMINIO}"
GESTOR_JID = f"gestor@{DOMINIO}"
EXAMES_JID = f"exames@{DOMINIO}"

CONSULTORIOS = {
    "Medicina Interna": f"consultorio_medicina@{DOMINIO}",
    "Ortopedia": f"consultorio_ortopedia@{DOMINIO}",
    "Pediatria": f"consultorio_pediatria@{DOMINIO}",
}


def jid_doente(numero):
    return f"doente{numero}@{DOMINIO}"
