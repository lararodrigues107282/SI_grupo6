from spade.agent import Agent
from Behaviours.clientrequest import ClientRequest
from Behaviours.clientescuta import ClientEscuta

class TriagemAgent(Agent):
    async def setup (self):
            self.a = ClientRequest()
            self.add_behaviour(self.a)

            self.b = ClientEscuta()
            self.add_behaviour(self.b)