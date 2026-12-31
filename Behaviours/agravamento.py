import random
import jsonpickle
from spade.behaviour import PeriodicBehaviour
from spade.message import Message

from config import TRIAGEM_JID

class Agravamento(PeriodicBehaviour):
    async def on_start(self):
        print("Agravamento behaviour is running")

    async def run(self):
        if self.agent.chamado:
            self.kill()
            return
        d = self.agent.info
        if d.prioridade == "Vermelho" or random.random() > 0.1:
            return  

        d.SPO2 = max(80, d.SPO2 - 3)
        d.FreqCardiaca += 15
        d.FreqRespiratoria += 3
        d.Temperatura = round(min(41.0, d.Temperatura + 0.4), 1)
        d.dor = min(10, d.dor + 1)
        d.retriagem = True

        msg = Message(to=TRIAGEM_JID)
        msg.set_metadata("performative", "request")
        msg.body = jsonpickle.encode(d)
        d.em_retriagem = True
        await self.send(msg)
        print(f"{self.agent.jid} piorou e pediu retriagem")

        resposta = await self.receive(timeout=10)
        if resposta:
            senha = jsonpickle.decode(resposta.body)
            d.prioridade = senha.prioridade
            print(f"{self.agent.jid}: nova prioridade {senha.prioridade}")
        d.em_retriagem = False