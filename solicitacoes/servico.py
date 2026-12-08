def aprovar(quem, numero):

    pedido = _buscar_ou_404(numero)

    _conferir(pedido.aprovar(quem))

    repo.atualizar(pedido)          # novo: grava o status e o histórico no banco

    return pedido.para_dicionario()

# dentro de reprovar()
_conferir(pedido.reprovar(quem))
repo.atualizar(pedido)

# dentro de avancar()
_conferir(pedido.avancar(quem))
repo.atualizar(pedido)

# dentro de cancelar()
_conferir(pedido.cancelar(quem))
repo.atualizar(pedido)

if quem.supervisor is None:

        raise recusado("Seu cadastro não tem supervisor.")

if len(itens) == 0:                  # novo: pedido vazio não entra

        raise recusado("Inclua pelo menos um item.")

