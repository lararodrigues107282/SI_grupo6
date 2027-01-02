import asyncio
import random
import time

from spade.behaviour import OneShotBehaviour, PeriodicBehaviour
from spade.message import Message

from config import ESCALA

DURACAO = {"Vermelho": (30, 45), "Laranja": (25, 35), "Amarelo": (15, 25),
           "Verde": (10, 20), "Azul": (5, 15)}          # minutos (valores assumidos)
DESLOCACAO = 2  # minutos até ao consultório


class Despacho(PeriodicBehaviour):
    async def on_start(self):
        print("Despacho behaviour is running")


    async def run(self):
        a = self.agent
        while a.ocupados < a.medicos and len(a.fila):
            senha, regresso = a.fila.proximo()
            a.ocupados += 1
            a.em_consulta[senha.jid_doente] = senha
            a.cancelar[senha.jid_doente] = asyncio.Event()
            a.add_behaviour(Consulta(senha, regresso))


class Consulta(OneShotBehaviour):
    def __init__(self, senha, regresso):
        super().__init__()
        self.senha = senha
        self.regresso = regresso

    async def run(self):
        a, s = self.agent, self.senha
        jid = s.jid_doente
        cancelada = a.cancelar[jid]
        try:
            if not self.regresso:
                espera = (time.time() - s.hora_emissao) / ESCALA
                a.esperas.setdefault(s.prioridade, []).append(espera)
            a.log(f"a atender {jid} ({s.prioridade})")
            await self.avisa(jid, "Chamado")
            minutos = random.randint(*DURACAO[s.prioridade])
            if self.regresso:
                minutos //= 2
            try:
                await asyncio.wait_for(cancelada.wait(), (DESLOCACAO + minutos) * ESCALA)
                return  # o doente desistiu
            except asyncio.TimeoutError:
                pass

            # PENDENTE (Tikki): aqui decide-se se o doente precisa de exame.
            # Se sim: guardar em a.em_exame, enviar o pedido e não dar alta.
            a.altas.add(jid)
            await self.avisa(jid, "Alta")
            a.log(f"alta: {jid}")
        finally:
            a.em_consulta.pop(jid, None)
            a.cancelar.pop(jid, None)
            a.ocupados -= 1

    async def avisa(self, jid, texto):
        msg = Message(to=jid)
        msg.set_metadata("performative", "inform")
        msg.set_metadata("origem", "consultorio")
        msg.body = texto
        await self.send(msg)
