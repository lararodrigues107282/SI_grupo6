from spade.agent import Agent
from Behaviours.triagem_escuta import TriagemEscuta

class TriagemAgent(Agent):
    async def setup (self):
            self.a = TriagemEscuta()
            self.add_behaviour(self.a)