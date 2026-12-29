from spade.behaviour import OneShotBehaviour
from Classes.InfoDoente import InfoDoente
from spade.message import Message
import time
import jsonpickle
import random

class DoenteChega(OneShotBehaviour):
    async def on_start(self):
        print("DoenteChega behaviour is running")

    async def run(self):

        idade = random.randint(1, 100)
        dor = random.randint(1, 10)
        sintomas = random.choice(["febre", "tosse", "dor de cabeça", "náusea", "vômito", "diarreia"])
        SPO2 = random.randint(80, 100)
        FreqCardiaca = random.randint(60, 100)
        FreqRespiratoria = random.randint(12, 20)
        Temperatura = random.uniform(36.0, 40.0)
        jid = str(self.agent.jid)
        hora = time.strftime("%H:%M:%S", time.localtime())

        doente_info = InfoDoente(jid, idade, dor, sintomas, SPO2, FreqCardiaca, FreqRespiratoria, Temperatura, hora_chegada=hora)

        msg = Message(to="triagem@KalikaPC")
        msg.set_metadata("performative", "request")
        msg.body = jsonpickle.encode(doente_info)

        await self.send(msg)