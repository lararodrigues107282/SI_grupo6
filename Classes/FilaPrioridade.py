import time
from config import ESCALA

NIVEIS = {"Vermelho": 0, "Laranja": 1, "Amarelo": 2, "Verde": 3, "Azul": 4}
TEMPO_ALVO = {"Vermelho": 0, "Laranja": 10, "Amarelo": 60, "Verde": 120, "Azul": 240}  # minutos


def mudar_prioridade(senha, prioridade):
    if senha.prioridade != prioridade:
        senha.prioridade_anterior, senha.prioridade = senha.prioridade, prioridade
        senha.tempo_alvo = TEMPO_ALVO[prioridade]
        senha.retriagem = True


class FilaPrioridade:
    

    def __init__(self):
        self.doentes = {}  # jid -> (senha, regresso_de_exame)

    def adicionar(self, senha, regresso=False):
        self.doentes[senha.jid_doente] = (senha, regresso)

    def nivel_efetivo(self, senha, agora):
        
        nivel = NIVEIS[senha.prioridade]
        if nivel > 2:
            alvo = senha.tempo_alvo
            if not isinstance(alvo, (int, float)) or alvo <= 0:
                alvo = TEMPO_ALVO[senha.prioridade]
            espera = (agora - senha.hora_emissao) / ESCALA
            nivel = max(2, nivel - max(0, int(espera // alvo)))
        return nivel

    def proximo(self, agora=None):
        
        if not self.doentes:
            return None
        if agora is None:
            agora = time.time()

        def ordem(jid):
            senha, regresso = self.doentes[jid]
            return (self.nivel_efetivo(senha, agora), not regresso, senha.hora_emissao)

        return self.doentes.pop(min(self.doentes, key=ordem))

    def atualizar(self, jid, prioridade):
        
        if jid not in self.doentes:
            return False
        mudar_prioridade(self.doentes[jid][0], prioridade)
        return True

    def remover(self, jid):
        return self.doentes.pop(jid, None)

    def remover_prioridades(self, prioridades):
        jids = [j for j, (s, r) in self.doentes.items() if s.prioridade in prioridades and not r]
        for j in jids:
            del self.doentes[j]
        return jids

    def contagem(self):
        total = {cor: 0 for cor in NIVEIS}
        for senha, _ in self.doentes.values():
            total[senha.prioridade] += 1
        return total

    def __len__(self):
        return len(self.doentes)
