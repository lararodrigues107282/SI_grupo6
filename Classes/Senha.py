class Senha:
    def __init__(self, jid_doente, especialidade, prioridade, tempo_alvo, hora_emissao, estado = "Em espera", retriagem = False, prioridade_anterior = None):
        self.jid_doente = jid_doente
        self.especialidade = especialidade
        self.prioridade = prioridade
        self.tempo_alvo = tempo_alvo
        self.hora_emissao = hora_emissao
        self.estado = estado
        self.retriagem = retriagem
        self.prioridade_anterior = prioridade_anterior

    def get_jid_doente(self):
        return self.jid_doente

    def set_jid_doente(self, jid_doente):
        self.jid_doente = jid_doente

    def get_especialidade(self):
        return self.especialidade

    def set_especialidade(self, especialidade):
        self.especialidade = especialidade

    def get_prioridade(self):
        return self.prioridade

    def set_prioridade(self, prioridade):
        self.prioridade = prioridade

    def get_tempo_alvo(self):
        return self.tempo_alvo

    def set_tempo_alvo(self, tempo_alvo):
        self.tempo_alvo = tempo_alvo

    def get_hora_emissao(self):
        return self.hora_emissao

    def set_hora_emissao(self, hora_emissao):
        self.hora_emissao = hora_emissao

    def get_estado(self):
        return self.estado

    def set_estado(self, estado):
        self.estado = estado

    def get_retriagem(self):
        return self.retriagem

    def set_retriagem(self, retriagem):
        self.retriagem = retriagem

    def get_prioridade_anterior(self):
        return self.prioridade_anterior

    def set_prioridade_anterior(self, prioridade_anterior):
        self.prioridade_anterior = prioridade_anterior

    