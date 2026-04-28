class Jogo:
    def __init__(self, id_jogo, titulo, console, genero, publisher, developer, critic_score, total_sales, sales_na, sales_jp, sales_pal, other_sales, release_date):
        self.id_jogo = id_jogo
        self.titulo = titulo
        self.console = console
        self.genero = genero
        self.publisher = publisher
        self.developer = developer
        self.critic_score = critic_score
        self.total_sales = total_sales
        self.sales_na = sales_na
        self.sales_jp = sales_jp
        self.sales_pal = sales_pal
        self.other_sales = other_sales
        self.release_date = release_date
        
    def exibir(self):
        print(f"ID: {self.id_jogo} | Titulo: {self.titulo} | Console: {self.console} | Genero: {self.genero} | Publisher: {self.publisher} | Developer: {self.developer} | Nota: {self.critic_score:.1f} | Vendas Totais: {self.total_sales:.2f} | Vendas A.N: {self.sales_na:.2f} | Vendas JP: {self.sales_jp:.2f} | Vendas UE: {self.sales_pal:.2f} | Vendas Misc.: {self.other_sales:.2f} | Data Lançamento: {self.release_date}")
        
    def linha_backlog(self):
        return f"{self.id_jogo} | {self.titulo} | {self.console}"
    
    def linha_recentes(self):
        return f"{self.id_jogo} | {self.titulo} | {self.console}"