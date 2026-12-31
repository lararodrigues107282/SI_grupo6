from spade.behaviour import CyclicBehaviour

class DoenteEscuta(CyclicBehaviour):
    async def on_start(self):
        print("DoenteEscuta behaviour is running")
        
    async def run(self):
        msg = await self.receive(timeout=10)
        if msg:
            if msg.body == "Chamado":
                self.agent.chamado = True
                print(f"{self.agent.jid} foi chamado para a consulta")
            elif msg.body == "Alta":
                print(f"{self.agent.jid} teve alta")
                await self.agent.stop()