from spade.agent import Agent
from spade.template import Template
from Behaviours.doente_chega import DoenteChega
from Behaviours.doente_escuta import DoenteEscuta


class DoenteAgent(Agent):
    async def setup (self):
            self.chamado = False
            self.add_behaviour(DoenteChega(), Template(metadata={"origem": "triagem"}))
            self.add_behaviour(DoenteEscuta(), Template(metadata={"origem": "consultorio"}))
