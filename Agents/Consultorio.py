from spade.agent import Agent

from Behaviours.consultorio_atende import Despacho
from Behaviours.consultorio_estado import EnviaEstado
from Behaviours.consultorio_recebe import RecebeMensagens
from Classes.FilaPrioridade import FilaPrioridade
from config import ESCALA


class ConsultorioAgent(Agent):
    

    def __init__(self, jid, password, especialidade):
        super().__init__(jid, password)
        self.especialidade = especialidade

    async def setup(self):
        self.fila = FilaPrioridade()
        self.medicos = 1        # PENDENTE (Allan): reforço de médicos
        self.ocupados = 0
        self.em_consulta = {}   # jid -> senha
        self.em_exame = {}      # jid -> senha (PENDENTE: Tikki)
        self.altas = set()
        self.cancelar = {}      # jid -> asyncio.Event da consulta em curso
        self.esperas = {}       # cor -> [minutos até à 1.ª consulta]
        self.add_behaviour(RecebeMensagens())
        self.add_behaviour(Despacho(period=ESCALA))
        self.add_behaviour(EnviaEstado(period=10 * ESCALA))

    def log(self, texto):
        print(f"[{self.especialidade}] {texto}")
