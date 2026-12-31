from spade.behaviour import CyclicBehaviour
from Classes.Senha import Senha
from Classes.regras import classificar
from spade.message import Message
from config import CONSULTORIOS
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
                chegada = time.strftime("%H:%M:%S", time.localtime(doente_info.hora_chegada))
                print(f"Idade: {doente_info.idade}, Dor: {doente_info.dor}, Sintomas: {doente_info.sintomas}, SPO2: {doente_info.SPO2}, FreqCardiaca: {doente_info.FreqCardiaca}, FreqRespiratoria: {doente_info.FreqRespiratoria}, Temperatura: {doente_info.Temperatura}, Hora Chegada: {chegada}")
                cor, tempo, especialidade = classificar(doente_info)
                anterior = doente_info.prioridade
                doente_info.prioridade = cor
                doente_info.especialidade = especialidade
                print(f"Classificação: {cor} ({tempo} min), {especialidade}")

                senha = Senha(doente_info.JID, especialidade, cor, tempo, time.time())

                senha.retriagem = doente_info.retriagem
                senha.prioridade_anterior = anterior

                resposta = msg.make_reply()
                resposta.set_metadata("performative", "inform")
                resposta.set_metadata("origem", "triagem")
                resposta.body = jsonpickle.encode(senha)
                await self.send(resposta)

                copia = Message(to=CONSULTORIOS[especialidade])
                copia.set_metadata("performative", "inform")
                copia.body = resposta.body
                await self.send(copia)
                
            if p == "cancel":
                doente_info = jsonpickle.decode(msg.body)
                print(f"Triagem recebeu a desistencia de {doente_info.JID}")

                msg_consultorio = Message(to=CONSULTORIOS[doente_info.especialidade])
                msg_consultorio.set_metadata("performative", "cancel")

                msg_consultorio.body = jsonpickle.encode(doente_info)
                await self.send(msg_consultorio)

        else:
            print("Triagem did not receive any message within the timeout period.")
