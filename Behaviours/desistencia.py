import random
import jsonpickle
import time
from spade.behaviour import PeriodicBehaviour
from spade.message import Message

from config import TRIAGEM_JID

class Desistencia(PeriodicBehaviour):
    async def on_start(self):
            print("Desistencia behaviour is running")
            self.paciencia = random.randint(30, 90)

    async def run(self):
          if self.agent.chamado:
            self.kill()
            return
          agora = time.time()
          info = self.agent.info

          if info.prioridade in ["Verde", "Azul"] and (agora - info.hora_chegada)>= self.paciencia and info.em_retriagem == False:
                info.estado = "Desistiu"

                msg = Message(to=TRIAGEM_JID)
                msg.set_metadata("performative", "cancel")
                msg.body = jsonpickle.encode(info)

                await self.send(msg)
                print(f"{self.agent.jid} desistiu do atendimento")

                await self.agent.stop()