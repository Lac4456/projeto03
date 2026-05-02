from datetime import date

class SessaoJogo:
    def __init__(self, jogo, tempo_da_sessao, tempo_total_apos_sessao):
        self.jogo = jogo
        self.tempo_jogado = tempo_da_sessao
        self.data_sessao = date.today()
        self.status = self.definir_status(tempo_total_apos_sessao)
        self.percentual_simulado = self.definir_percentual()

    def definir_status(self, tempo_total):
        if tempo_total < 2:
            return "Iniciado"
        elif tempo_total < 10:
            return "Em progresso"
        elif tempo_total < 20:
            return "Muito jogado"
        else:
            return "Finalizado"

    def definir_percentual(self):
        mapa_progresso = {
            "Iniciado": "5%",
            "Em progresso": "33%",
            "Muito jogado": "66%",
            "Finalizado": "100%"
        }
        return mapa_progresso.get(self.status, "0%")

    def exibir_sessao(self):
        print(f"Sessão recente: ID: {self.jogo.id_jogo} | Titulo: {self.jogo.titulo} | Plataforma: {self.jogo.console} | Genero: {self.jogo.genero} | Data: {self.data_sessao} | Progresso: {self.percentual_simulado} | Status: {self.status}")

    def linha_resumo(self):
        return f"{self.jogo.id_jogo} | {self.jogo.titulo} | {self.jogo.genero} | {self.tempo_jogado} | {self.percentual_simulado} | {self.data_sessao}"