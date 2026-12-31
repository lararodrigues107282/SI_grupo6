from spade.behaviour import OneShotBehaviour
from Behaviours.desistencia import Desistencia
from Classes.InfoDoente import InfoDoente
from Classes.perfis import gerar_sinais
from Behaviours.agravamento import Agravamento
from config import TRIAGEM_JID
from spade.message import Message
from spade.template import Template
import time
import jsonpickle
import random

class DoenteChega(OneShotBehaviour):
    async def on_start(self):
        print("DoenteChega behaviour is running")

    async def run(self):

        idade = random.randint(1, 100)
        sintomas = random.choice(["febre", "tosse", "dor de cabeça", "náusea", "vômito", "diarreia",
                          "queda", "dor no joelho", "entorse no tornozelo"])
        sinais = gerar_sinais(idade)
        jid = str(self.agent.jid)
        hora = time.time()

        doente_info = InfoDoente(jid, idade, sintomas=sintomas, hora_chegada=hora, **sinais)

        msg = Message(to=TRIAGEM_JID)
        msg.set_metadata("performative", "request")
        msg.body = jsonpickle.encode(doente_info)

        await self.send(msg)

        resposta = await self.receive(timeout=10)
        if resposta:
            if resposta.get_metadata("performative") == "inform":
                senha = jsonpickle.decode(resposta.body)
                print(f"{self.agent.jid} recebeu a senha: {senha.prioridade}, {senha.especialidade}")
                doente_info.prioridade = senha.prioridade
                doente_info.especialidade = senha.especialidade
                self.agent.info = doente_info
                self.agent.add_behaviour(Agravamento(period=5), Template(metadata={"origem": "triagem"}))
                self.agent.add_behaviour(Desistencia(period=5))
        else:
            print("Não recebi resposta da triagem.")