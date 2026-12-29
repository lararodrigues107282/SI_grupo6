from spade.behaviour import OneShotBehaviour
from Classes.InfoDoente import InfoDoente
from Classes.perfis import gerar_sinais
from spade.message import Message
import time
import jsonpickle
import random

class DoenteChega(OneShotBehaviour):
    async def on_start(self):
        print("DoenteChega behaviour is running")

    async def run(self):

        idade = random.randint(1, 100)
        sintomas = random.choice(["febre", "tosse", "dor de cabeça", "náusea", "vômito", "diarreia"])
        sinais = gerar_sinais(idade)
        jid = str(self.agent.jid)
        hora = time.strftime("%H:%M:%S", time.localtime())

        doente_info = InfoDoente(jid, idade, sintomas=sintomas, hora_chegada=hora, **sinais)

        msg = Message(to="triagem@KalikaPC")
        msg.set_metadata("performative", "request")
        msg.body = jsonpickle.encode(doente_info)

        await self.send(msg)