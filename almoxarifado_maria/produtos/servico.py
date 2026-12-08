
# produtos/servico.py
# Regras de produtos e estoque

from api.erros import nao_encontrado, proibido, recusado
from produtos import repositorio as repo


# Qualquer pessoa logada pode visualizar o estoque
def listar(quem):
    if not quem.pode("ver_produtos"):
        raise proibido()

    return repo.almoxarifado().listar()


# Registrar entrada de produtos no estoque
def entrada(quem, codigo, qtd):

    if not quem.pode("movimentar_estoque"):
        raise proibido("Só o almoxarifado movimenta o estoque.")

    if qtd <= 0:
        raise recusado("A quantidade precisa ser maior que zero.")

    if not repo.almoxarifado().entrada(codigo, qtd):
        raise nao_encontrado("Produto não encontrado.")

    produto = repo.buscar(codigo)

    return produto.listar_produtos()


# Registrar saída de produtos do estoque
def saida(quem, codigo, qtd):

    if not quem.pode("movimentar_estoque"):
        raise proibido("Só o almoxarifado movimenta o estoque.")

    if qtd <= 0:
        raise recusado("A quantidade precisa ser maior que zero.")

    produto = repo.buscar(codigo)

    if not produto:
        raise nao_encontrado("Produto não encontrado.")

    if not produto.saida(qtd):
        raise recusado(
            "Saldo insuficiente: há "
            + str(produto.quantidade)
            + " em estoque."
        )

    return produto.listar_produtos()
