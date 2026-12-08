class Produto:
    #aqui fica as informações do produto
    def __init__(self, nome = None , preco = 0.0, quantidade = 0, categoria = None, peso = 0 , codigo = None):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade
        self.categoria = categoria 
        self.peso = peso
        self.codigo = codigo

    #em falta, repor ou ok 
    def situacao(self):
        if self.quantidade == 0:
            return "Em falta"
        elif self.quantidade < 8:
            return "Repor"
        else: 
            return "Ok"

    #evolve os dados em um dicionairio: é isoo que a API vai enviar    
    def listar_produtos(self): 
        return{
            "nome": self.nome,
            "preco": self.preco,
            "categoria": self.quantidade,
            "peso": self.codigo,
        }

    #etrada: soma a quantidade que chegou
    def entrada(self,qtd):
        self.quantidade = self.quantidade + qtd
    # Saída: só tira se houver estoque
    # Devolve True quando deu certo e False quando foi recusada
    def retirada(self, qtd):
        if qtd <= self.quantidade:
            self.quantidade = self.quantidade - qtd
            return True
        return False 
