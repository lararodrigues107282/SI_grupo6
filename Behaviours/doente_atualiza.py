from spade.behaviour import PeriodicBehaviour
from Classes.InfoDoente import InfoDoente
from Classes.perfis import gerar_sinais
from spade.message import Message
import time
import jsonpickle
import random

class DoenteAtualiza(PeriodicBehaviour):
    async def on_start(self):
        print("DoenteAtualiza behaviour is running")

    async def run(self):
        pass