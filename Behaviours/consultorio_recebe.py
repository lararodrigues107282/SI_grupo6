import jsonpickle
from spade.behaviour import CyclicBehaviour

from Classes.FilaPrioridade import NIVEIS, mudar_prioridade
from Classes.Senha import Senha


class RecebeMensagens(CyclicBehaviour):
    async def on_start(self):
        print("RecebeMensagens behaviour is running")

    async def run(self):
        msg = await self.receive(timeout=5)
        if not msg:
            return
        try:
            dados = jsonpickle.decode(msg.body)
        except ValueError:
            dados = None
        if msg.get_metadata("performative") == "cancel" and hasattr(dados, "JID"):
            self.desistencia(dados.JID)
        elif isinstance(dados, Senha):
            self.nova_senha(dados)
        else:
            self.agent.log(f"mensagem ignorada de {msg.sender}")

    def nova_senha(self, senha):
        a, jid = self.agent, senha.jid_doente
        if senha.especialidade != a.especialidade:
            a.log(f"senha rejeitada: {jid} é de {senha.especialidade}")
            return
        if senha.prioridade not in NIVEIS or not isinstance(senha.hora_emissao, (int, float)):
            a.log(f"senha rejeitada: {jid}, prioridade={senha.prioridade!r}, "
                  f"hora_emissao={senha.hora_emissao!r}")
            return

        if a.fila.atualizar(jid, senha.prioridade):
            a.log(f"atualização na fila: {jid} ({senha.prioridade})")
            return
        for grupo in (a.em_consulta, a.em_exame):
            if jid in grupo:
                mudar_prioridade(grupo[jid], senha.prioridade)
                a.log(f"atualização fora da fila: {jid} ({senha.prioridade})")
                return
        if jid in a.altas:
            if senha.retriagem:  # re-triagem atrasada de quem já teve alta
                return
            a.altas.discard(jid)  # nova visita
        a.fila.adicionar(senha)
        a.log(f"entrou na fila: {jid} ({senha.prioridade})")

    def desistencia(self, jid):
        a = self.agent
        a.fila.remover(jid)
        a.em_exame.pop(jid, None)
        a.altas.add(jid)
        if jid in a.cancelar:  # já estava em consulta: liberta o médico
            a.cancelar[jid].set()
        a.log(f"desistência: {jid}")

    # ---- Ainda sem mensagens associadas: acordar formatos com os colegas ----

    def regressar_de_exame(self, jid):
        """need to wait for tikki: chamar quando chegar o resultado de um exame."""
        pass

    def redirecionar(self, prioridades):
        """need to wiat for allan: removes pacients and reorganizes the queue."""
        pass
