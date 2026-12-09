# controle_acesso.py — a classe ControleAcesso guarda os usuários e cuida do login
# É a mesma ideia do Almoxarifado: uma classe que guarda uma lista de objetos.

import secrets
from usuarios.papeis import papeis_validos

# Mensagem para matrícula inexistente e senha errada
CREDENCIAL_INVALIDA = "Matrícula ou senha inválida."


class ControleAcesso:

    # Construtor: começa sem usuários e sem ninguém logado
    def __init__(self):
        self.usuarios = []
        self.sessoes = {}

    # Devolve o Usuario com essa matrícula, ou None
    def buscar(self, matricula):
        for u in self.usuarios:
            if u.matricula == matricula:
                return u
        return None

    # Guarda um usuário novo
    def cadastrar(self, usuario):
        achado = self.buscar(usuario.matricula)

        if achado is not None:
            return False

        self.usuarios.append(usuario)
        return True
