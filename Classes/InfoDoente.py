
class InfoDoente:
    def __init__(self, JID, idade, dor, sintomas, SPO2, FreqCardiaca, FreqRespiratoria, Temperatura, hora_chegada, retriagem = False, em_retriagem = False, especialidade = None, prioridade = None, senha = None, estado = "Chegada", hora_triagem = None):
        self.JID = JID
        self.estado = estado
        self.SPO2 = SPO2
        self.FreqCardiaca = FreqCardiaca
        self.FreqRespiratoria = FreqRespiratoria
        self.dor = dor
        self.sintomas = sintomas
        self.Temperatura = Temperatura
        self.prioridade = prioridade
        self.senha = senha
        self.idade = idade
        self.retriagem = retriagem
        self.em_retriagem = em_retriagem
        self.hora_chegada = hora_chegada
        self.especialidade = especialidade
        self.hora_triagem = hora_triagem

    def get_JID(self):
        return self.JID

    def set_JID(self, JID):
        self.JID = JID

    def get_estado(self):
        return self.estado  

    def set_estado(self, estado):
        self.estado = estado

    def get_SPO2(self):
        return self.SPO2

    def set_SPO2(self, SPO2):
        self.SPO2 = SPO2

    def get_FreqCardiaca(self):
        return self.FreqCardiaca

    def set_FreqCardiaca(self, FreqCardiaca):
        self.FreqCardiaca = FreqCardiaca

    def get_FreqRespiratoria(self):
        return self.FreqRespiratoria

    def set_FreqRespiratoria(self, FreqRespiratoria):
        self.FreqRespiratoria = FreqRespiratoria

    def get_dor(self):
        return self.dor

    def set_dor(self, dor):
        self.dor = dor

    def get_sintomas(self):
        return self.sintomas

    def set_sintomas(self, sintomas):
        self.sintomas = sintomas

    def get_Temperatura(self):
        return self.Temperatura

    def set_Temperatura(self, Temperatura):
        self.Temperatura = Temperatura

    def get_prioridade(self):
        return self.prioridade

    def set_prioridade(self, prioridade):
        self.prioridade = prioridade

    def get_senha(self):
        return self.senha

    def set_senha(self, senha):
        self.senha = senha

    def get_idade(self):
        return self.idade

    def set_idade(self, idade):
        self.idade = idade

    def get_hora_chegada(self):
        return self.hora_chegada

    def set_hora_chegada(self, hora_chegada): 
        self.hora_chegada = hora_chegada

    def get_retriagem(self):
        return self.retriagem

    def set_retriagem(self, retriagem):
        self.retriagem = retriagem

    def get_especialidade(self):
        return self.especialidade

    def set_especialidade(self, especialidade):
        self.especialidade = especialidade

    def get_hora_triagem(self):
        return self.hora_triagem

    def set_hora_triagem(self, hora_triagem):
        self.hora_triagem = hora_triagem

    def get_em_retriagem(self):
        return self.em_retriagem

    def set_em_retriagem(self, em_retriagem):
        self.em_retriagem = em_retriagem
