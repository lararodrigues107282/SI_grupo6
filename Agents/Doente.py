from spade.agent import Agent
from Behaviours.doente_chega import DoenteChega

class DoenteAgent(Agent):
    async def setup (self):
            self.a = DoenteChega()
            self.add_behaviour(self.a)
