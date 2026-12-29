from spade.behaviour import CyclicBehaviour
from Classes.InfoDoente import InfoDoente
from spade.message import Message
import time
import jsonpickle
import random

class TriagemEscuta(CyclicBehaviour):
    async def on_start(self):
        print("TriagemEscuta behaviour is running")

    async def run(self):
        msg = await self.receive(timeout=10)
        if msg:
            p = msg.get_metadata("performative")
            if p == "request":

                doente_info = jsonpickle.decode(msg.body)
                print(f"Triagem received message from {doente_info.JID}:")
                print(f"Idade: {doente_info.idade}, Dor: {doente_info.dor}, Sintomas: {doente_info.sintomas}, SPO2: {doente_info.SPO2}, FreqCardiaca: {doente_info.FreqCardiaca}, FreqRespiratoria: {doente_info.FreqRespiratoria}, Temperatura: {doente_info.Temperatura}, Hora Chegada: {doente_info.hora_chegada}")
        else:
            print("Triagem did not receive any message within the timeout period.")