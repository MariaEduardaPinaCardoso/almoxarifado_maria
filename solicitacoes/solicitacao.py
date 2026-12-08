
class SolicitacaoCompra:
    def __init__(self, numero, unidade, solicitante, supervisor):
        self.numero = numero
        self.unidade = unidade
        self.solicitante = solicitante
        self.supervisor = supervisor
        self.status = "solicitado"
        self.itens = []
        self.historico = []
@classmethod



def do_banco(cls, linha, itens, historico):

        pedido = cls(linha["numero"], linha["unidade"],

                     linha["solicitante"], linha["supervisor"])

        pedido.status = linha["status"]

        pedido.itens = itens

        pedido.historico = historico

        return pedido