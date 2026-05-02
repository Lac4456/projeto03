from filabacklog import FilaBacklog
from pilharecentes import PilhaRecentes
from jogo import Jogo
from sessaojogo import SessaoJogo
import csv
from operator import attrgetter
import os

class SteamPy:
    def __init__(self):
        self.backlog = FilaBacklog()
        self.pilha = PilhaRecentes()
        self.jogos = []           
        self.jogos_dict = {}      
        self.sessoes = []

        for arquivo, cabecalho in [
        ("backlog.txt", "id;titulo;console\n"),
        ("recentes.txt", "id;titulo;console\n"),
        ("historico_jogo.txt", "id;tempo_jogado;data_sessao\n")
    ]:
            if not os.path.exists(arquivo):
                with open(arquivo, "w", encoding="utf-8") as f:
                    f.write(cabecalho)

    def carregar_dataset(self, caminho_arquivo):
        contador_id = 1
        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            leitor = csv.reader(arquivo)
            next(leitor)
            for jogo in leitor:
                try:
                    novo_jogo = Jogo(
                        str(contador_id),
                        jogo[1],        
                        jogo[2],        
                        jogo[3],        
                        jogo[4],        
                        jogo[5],        
                        float(jogo[6]), 
                        float(jogo[7]), 
                        float(jogo[8]), 
                        float(jogo[9]), 
                        float(jogo[10]),
                        float(jogo[11]),
                        jogo[12]        
                    )
                    self.jogos.append(novo_jogo)
                    self.jogos_dict[novo_jogo.id_jogo] = novo_jogo
                    contador_id += 1
                except (ValueError, IndexError):
                    continue

    def tempo_total_jogo(self, id_jogo):
        total = 0.0
        for sessao in self.sessoes:
            if sessao.jogo.id_jogo == id_jogo:
                total += sessao.tempo_jogado
        return total

    def salvar_backlog(self, caminho_arquivo):
        with open(caminho_arquivo, "w", encoding="utf-8") as arquivo:
            arquivo.write("id;titulo;console\n")
            for jogo in self.backlog.dados:
                arquivo.write(f"{jogo.id_jogo};{jogo.titulo};{jogo.console}\n")

    def carregar_backlog(self, caminho_arquivo):
        if not os.path.exists(caminho_arquivo):
            return
        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            leitor = csv.reader(arquivo, delimiter=";")
            try:
                next(leitor)
            except StopIteration:
                return
            for linha in leitor:
                try:
                    if linha[0] in self.jogos_dict:
                        self.backlog.enqueue(self.jogos_dict[linha[0]])
                except (ValueError, IndexError):
                    continue

    def salvar_sessoes(self, caminho_arquivo):
        with open(caminho_arquivo, "w", encoding="utf-8") as arquivo:
            arquivo.write("id;tempo_jogado;data_sessao\n")
            for sessao in self.sessoes:
                arquivo.write(f"{sessao.jogo.id_jogo};{sessao.tempo_jogado};{sessao.data_sessao}\n")

    def carregar_sessoes(self, caminho_arquivo):
        if not os.path.exists(caminho_arquivo):
            return
        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            leitor = csv.reader(arquivo, delimiter=";")
            try:
                next(leitor)
            except StopIteration:
                return
            for linha in leitor:
                try:
                    if linha[0] in self.jogos_dict:
                        jogo = self.jogos_dict[linha[0]]
                        total = self.tempo_total_jogo(jogo.id_jogo)
                        sessao = SessaoJogo(jogo, float(linha[1]), total)
                        self.sessoes.append(sessao)
                except (ValueError, IndexError):
                    continue

    def salvar_recentes(self, caminho_arquivo):
        with open(caminho_arquivo, "w", encoding="utf-8") as arquivo:
            arquivo.write("id;titulo;console\n")
            for jogo in self.pilha.dados:
                arquivo.write(f"{jogo.id_jogo};{jogo.titulo};{jogo.console}\n")

    def carregar_recentes(self, caminho_arquivo):
        if not os.path.exists(caminho_arquivo):
            return
        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            leitor = csv.reader(arquivo, delimiter=";")
            try:
                next(leitor)
            except StopIteration:
                return
            for linha in leitor:
                try:
                    if linha[0] in self.jogos_dict:
                        self.pilha.push(self.jogos_dict[linha[0]])
                except (ValueError, IndexError):
                    continue
    def registrar_sessao(self, id_jogo, tempo_jogado):
        if id_jogo in self.jogos_dict:
            jogo = self.jogos_dict[id_jogo]
            total = self.tempo_total_jogo(jogo.id_jogo) + tempo_jogado
            sessao = SessaoJogo(jogo, tempo_jogado, total)
            self.sessoes.append(sessao)
            self.pilha.push(jogo)

    def buscar_por_nome(self, nome):
        resultados = []

        for jogo in self.jogos:
            if nome.lower() in jogo.titulo.lower():
                resultados.append(jogo)
        if not resultados:
                print("Nenhum jogo encontrado!")
        else:
            for jogo in resultados:
                print(f"Jogo encontrado: {jogo.titulo}")
        return resultados
    
    def filtrar_por_genero(self, genero):
        resultados = []

        for jogo in self.jogos:
            if genero.lower() == jogo.genero.lower():
                resultados.append(jogo)
        if not resultados:
            print("Nenhum jogo encontrado!")
        else:
            for jogo in resultados:
                print(f"Jogo encontrado: {jogo.titulo} | Genero: {jogo.genero}")
        return resultados

    def filtrar_por_console(self, console):
        resultados = []

        for jogo in self.jogos:
            if console.lower() == jogo.console.lower():
                resultados.append(jogo)
        if not resultados:
            print("Nenhum jogo encontrado!")
        else:
            for jogo in resultados:
                print(f"Jogo encontrado: {jogo.titulo} | Console: {jogo.console}")
        return resultados

    def filtrar_por_nota_minima(self, nota):
        resultados = []

        try:
            nota = float(nota)
        except ValueError:
            print("Digite uma nota válida!")
            return []

        for jogo in self.jogos:
            if jogo.critic_score >= nota:
                resultados.append(jogo)
        if not resultados:
            print("Nenhum jogo encontrado!")
        else:
            for jogo in resultados:
                print(f"Jogo encontrado: {jogo.titulo} | Nota: {jogo.critic_score:.1f}")
        return resultados


    def filtrar_por_vendas_minimas(self, vendas):
        resultados = []

        try:
            vendas = float(vendas)
        except ValueError:
            print("Digite um número valido!")
            return []

        for jogo in self.jogos:
            if jogo.total_sales >= vendas:
                resultados.append(jogo)
        if not resultados:
            print("Nenhum jogo encontrado!")
        else:
            for jogo in resultados:
                print(f"Jogo encontrado: {jogo.titulo} | Vendas: {jogo.total_sales:.1f}")
        return resultados

    def filtrar_por_publisher(self, publisher):
        resultados = []

        for jogo in self.jogos:
            if publisher.lower() in jogo.publisher.lower():
                resultados.append(jogo)
        if not resultados:
            print("Nenhum jogo encontrado!")
        else:
            for jogo in resultados: 
                print(f"Jogo encontrado: {jogo.titulo} | Publisher: {jogo.publisher}")
        return resultados

    def ordenar_jogos(self, criterio):
        criterios = {
            "titulo": "titulo",
            "nota": "critic_score",
            "vendas": "total_sales",
            "data": "release_date",
            "console": "console",
            "genero": "genero"
        }
        if criterio not in criterios:
            print("Critério Invalido")
            return None
        resultados = sorted(self.jogos, key=attrgetter(criterios[criterio]))
        return resultados

    def gerar_recomendacoes(self):
        contagem_genero = {}
        if not self.sessoes:
            print("Nenhuma sessão registrada para gerar recomendações!")
            return None
        
        for sessao in self.sessoes:
            genero = sessao.jogo.genero
            if genero not in contagem_genero:
                contagem_genero[genero] = 0
            contagem_genero[genero] += 1
        gen_favorito = max(contagem_genero, key=contagem_genero.get)

        contagem_console = {}
        for sessao in self.sessoes:
            console = sessao.jogo.console
            if console not in contagem_console:
                contagem_console[console] = 0
            contagem_console[console] += 1
        console_favorito = max(contagem_console, key=contagem_console.get)
        
        contagem_publisher = {}
        for sessao in self.sessoes:
            publisher = sessao.jogo.publisher
            if publisher not in contagem_publisher:
                contagem_publisher[publisher] = 0
            contagem_publisher[publisher] += 1
        publisher_favorita = max(contagem_publisher, key=contagem_publisher.get)

        jogos_jogados = []
        for sessao in self.sessoes:
            jogos_jogados.append(sessao.jogo)

        resultados = []
        for jogo in self.jogos:
            if jogo.genero == gen_favorito and jogo.console == console_favorito and jogo.publisher == publisher_favorita and jogo not in jogos_jogados and jogo not in self.backlog.dados:
                resultados.append(jogo)

        if not resultados:
            print("Nenhuma recomendação disponivel!")
        else:
            for jogo in resultados:
                jogo.exibir()
        return resultados
    
    def montar_ranking(self):
        if not self.sessoes:
            print("Nenhuma sessão registrada!")
            return
        
        jogos_jogados = []
        for sessao in self.sessoes:
            if sessao.jogo not in jogos_jogados:
                jogos_jogados.append(sessao.jogo)

        ranking_tempo = sorted(jogos_jogados, key=lambda jogo: self.tempo_total_jogo(jogo.id_jogo), reverse=True)

        print("\n=== TOP JOGOS MAIS JOGADOS ===")
        for i, jogo in enumerate(ranking_tempo, start=1):
            print(f"Posição: {i} | Jogo: {jogo.titulo} | Tempo Total: {self.tempo_total_jogo(jogo.id_jogo)}")

        contagem_genero = {}
        for sessao in self.sessoes:
            genero = sessao.jogo.genero
            if genero not in contagem_genero:
                contagem_genero[genero] = 0
            contagem_genero[genero] += 1
        ranking_genero = sorted(contagem_genero, key=contagem_genero.get, reverse=True )

        print("\n=== GENEROS MAIS JOGADOS ===")
        for i, genero in enumerate(ranking_genero, start=1):
            print(f"Posição: {i} | Genero: {genero} | Qtd: {contagem_genero[genero]}")

        contagem_console = {}
        for sessao in self.sessoes:
            console = sessao.jogo.console
            if console not in contagem_console:
                contagem_console[console] = 0
            contagem_console[console] += 1
        ranking_console = sorted(contagem_console, key=contagem_console.get, reverse=True)

        print("\n=== CONSOLES MAIS JOGADOS ===")
        for i, console in enumerate(ranking_console, start=1):
            print(f"Posição: {i} | Console: {console} | Qtd: {contagem_console[console]}")

        ranking_nota = sorted(jogos_jogados, key=lambda jogo: jogo.critic_score, reverse=True)

        print("\n=== RANKING POR NOTA ===")
        for i, jogo in enumerate(ranking_nota, start=1):
            print(f"Posição: {i} | Jogo: {jogo.titulo} | Nota: {jogo.critic_score:.1f}")

    def exibir_dashboard(self):
        if not self.sessoes:
            print("Nenhuma sessão registrada!")
            return None
        print("\n===== DASHBOARD STEAMPY =====")
        print(f"Total de jogos no catalogo: {len(self.jogos)}")
        print(f"Total de jogos no backlog: {self.backlog.tamanho()}")
        print(f"Total de jogos recentes: {self.pilha.tamanho()}")
        print(f"Total de sessões jogadas: {len(self.sessoes)}")

        jogos_jogados = []
        for sessao in self.sessoes:
            if sessao.jogo not in jogos_jogados:
                jogos_jogados.append(sessao.jogo)

        tempo_total = 0.0
        for sessao in self.sessoes:
            tempo_total += sessao.tempo_jogado
        print(f"Tempo total jogado: {tempo_total:.1f}h")

        media_horas = tempo_total / len(self.sessoes)
        print(f"Média de horas por sessão: {media_horas:.1f}h")

        nota_media = sum(jogo.critic_score for jogo in jogos_jogados) / len(jogos_jogados)
        print(f"Nota média dos jogos jogados: {nota_media:.1f}")

        jogo_mais_jogado = max(jogos_jogados, key=lambda jogo: self.tempo_total_jogo(jogo.id_jogo))
        jogo_mais_popular = max(jogos_jogados, key=lambda jogo: jogo.total_sales)
        jogo_melhor_nota = max(jogos_jogados, key=lambda jogo: jogo.critic_score)
        print(f"Jogo mais jogado: {jogo_mais_jogado.titulo}")
        print(f"Jogo mais popular: {jogo_mais_popular.titulo}")
        print(f"Jogo com a melhor nota: {jogo_melhor_nota.titulo}")

        contagem_status = {}
        for sessao in self.sessoes:
            status = sessao.status
            if status not in contagem_status:
                contagem_status[status] = 0
            contagem_status[status] += 1

        print(f"Iniciados: {contagem_status.get('Iniciado', 0)}")
        print(f"Em progresso: {contagem_status.get('Em progresso', 0)}")
        print(f"Muito jogados: {contagem_status.get('Muito jogado', 0)}")
        print(f"Finalizados: {contagem_status.get('Finalizado', 0)}")

        contagem_genero = {}
        for sessao in self.sessoes:
            genero = sessao.jogo.genero
            if genero not in contagem_genero:
                contagem_genero[genero] = 0
            contagem_genero[genero] += 1

        contagem_console = {}
        for sessao in self.sessoes:
            console = sessao.jogo.console
            if console not in contagem_console:
                contagem_console[console] = 0
            contagem_console[console] += 1

        print(f"Genero favorito: {max(contagem_genero, key=contagem_genero.get)}")
        print(f"Console favorito: {max(contagem_console, key=contagem_console.get)}")

        recomendacoes = self.gerar_recomendacoes()
        if recomendacoes:
            print(f"Total de recomendações: {len(recomendacoes)}")

        print("==============================")

def menu():
    sistema = SteamPy()
    sistema.carregar_dataset("dataset.csv")
    sistema.carregar_backlog("backlog.txt")
    sistema.carregar_sessoes("historico_jogo.txt")
    sistema.carregar_recentes("recentes.txt")

    while True:
        print("\n====== STEAMPY ======")
        print("1|Listar Jogos")
        print("2|Buscar jogo por nome")
        print("3|Filtrar por genero")
        print("4|Filtrar por console")
        print("5|Filtrar por nota")
        print("6|Filtrar por vendas mínimas")
        print("7|Filtrar por publisher")
        print("8|Ordenar catálogo")
        print("9|Adicionar jogo ao backlog")
        print("10|Ver backlog")
        print("11|Jogar próximo do backlog")
        print("12|Ver jogos recentes")
        print("13|Retomar último jogo")
        print("14|Registrar sessão de jogo")
        print("15|Ver histórico completo")
        print("16|Ver recomendações")
        print("17|Ver ranking pessoal")
        print("18|Ver dashboard")
        print("19|Salvar backlog")
        print("20|Sair")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            for jogo in sistema.jogos:
                jogo.exibir()
        
        elif opcao == "2":
            nome = input("Digite o nome do jogo: ")
            sistema.buscar_por_nome(nome)

        elif opcao == "3":
            genero = input("Digite o genero do jogo: ")
            sistema.filtrar_por_genero(genero)

        elif opcao == "4":
            console = input("Digite o console: ")
            sistema.filtrar_por_console(console)

        elif opcao == "5":
            try:
                nota = float(input("Digite a nota do jogo (valor decimal): "))
                sistema.filtrar_por_nota_minima(nota)
            except ValueError:
                print("Digite uma nota valida")

        elif opcao == "6":
            try:
                vendas = float(input("Digite o numero de vendas do jogo (valor decimal): "))
                sistema.filtrar_por_vendas_minimas(vendas)
            except ValueError:
                print("Digite um valor de vendas valido!")

        elif opcao == "7":
            publisher = input("Digite a publisher do jogo: ")
            sistema.filtrar_por_publisher(publisher)
        
        elif opcao == "8":
            print("Criterios: titulo, nota, vendas, data, console, genero")
            criterio = input("Escolha o criterio: ")
            resultados = sistema.ordenar_jogos(criterio)
            if resultados:
                for jogo in resultados:
                    jogo.exibir()

        elif opcao == "9":
            id_jogo = input("Digite o id do jogo: ")
            if id_jogo in sistema.jogos_dict:
                sistema.backlog.enqueue(sistema.jogos_dict[id_jogo])
            else:
                print("ID não existe")

        elif opcao == "10":
            sistema.backlog.mostrar()

        elif opcao == "11":
            if sistema.backlog.tamanho() > 0:
                jogo = sistema.backlog.dequeue()
                print(f"Jogando: {jogo.titulo}")
                tempo = float(input("Digite o tempo nessa sessao (em horas): "))
                sistema.registrar_sessao(jogo.id_jogo, tempo)

        elif opcao == "12":
            sistema.pilha.mostrar()

        elif opcao == "13":
            jogo = sistema.pilha.topo()
            if jogo:
                print(f"Retomando: {jogo.titulo}")
                tempo = float(input("Digite o tempo jogado nessa sessão (em horas): "))
                sistema.registrar_sessao(jogo.id_jogo, tempo)
            else:
                print("Nenhum jogo recente para retomar!")

        elif opcao == "14":
            id_jogo = input("Digite o id do jogo: ")
            if id_jogo in sistema.jogos_dict:
                tempo = float(input("Digite o tempo jogado nessa sessão (em horas): "))
                sistema.registrar_sessao(id_jogo, tempo)
            else:
                print("ID não existe")

        elif opcao == "15":
            for sessao in sistema.sessoes:
                sessao.exibir_sessao()

        elif opcao == "16":
            sistema.gerar_recomendacoes()
        
        elif opcao == "17":
            sistema.montar_ranking()

        elif opcao == "18":
            sistema.exibir_dashboard()

        elif opcao == "19":
            sistema.salvar_backlog("backlog.txt")
            sistema.salvar_sessoes("historico_jogo.txt")
            sistema.salvar_recentes("recentes.txt")
            print("Dados salvos!")

        elif opcao == "20":
            sistema.salvar_backlog("backlog.txt")
            sistema.salvar_sessoes("historico_jogo.txt")
            sistema.salvar_recentes("recentes.txt")
            print("Até logo!")
            break

        else:
            print("Opção Invalida")

if __name__ == "__main__":
    menu()