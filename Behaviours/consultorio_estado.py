from spade.behaviour import PeriodicBehaviour


class EnviaEstado(PeriodicBehaviour):

  
    async def on_start(self):
        self.anterior = None

    async def run(self):
        a = self.agent
        estado = {
            "fila": {c: n for c, n in a.fila.contagem().items() if n},
            "ocupados": f"{a.ocupados}/{a.medicos}",
            "em_exame": len(a.em_exame),
        }
        if estado == self.anterior:
            return
        self.anterior = estado
        media = {c: round(sum(v) / len(v), 1) for c, v in a.esperas.items()}
        a.log(f"estado: {estado} | espera média (min): {media}")
        # have to wait for allan to get estado 
