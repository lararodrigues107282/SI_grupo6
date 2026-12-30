import random
import jsonpickle
from spade.behaviour import PeriodicBehaviour
from spade.message import Message

class Agravamento(PeriodicBehaviour):
    async def on_start(self):
        print("Agravamento behaviour is running")

    async def run(self):
        d = self.agent.info
        if d.prioridade == "Vermelho" or random.random() > 0.1:
            return  

        d.SPO2 = max(80, d.SPO2 - 3)
        d.FreqCardiaca += 15
        d.FreqRespiratoria += 3
        d.Temperatura = round(min(41.0, d.Temperatura + 0.4), 1)
        d.dor = min(10, d.dor + 1)
        d.retriagem = True

        msg = Message(to="triagem@KalikaPC")
        msg.set_metadata("performative", "request")
        msg.body = jsonpickle.encode(d)
        await self.send(msg)
        d.em_retriagem = True
        print(f"{self.agent.jid} piorou e pediu retriagem")

        resposta = await self.receive(timeout=10)
        if resposta:
            senha = jsonpickle.decode(resposta.body)
            d.em_retriagem = False
            d.prioridade = senha.prioridade
            print(f"{self.agent.jid}: nova prioridade {senha.prioridade}")