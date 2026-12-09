# controle_acesso.py — a classe ControleAcesso guarda os usuários e cuida do login
# É a mesma ideia da Almoxarifado: uma classe que guarda uma lista de objetos.

import secrets

from usuarios.papeis import papeis_validos

# A mesma mensagem para matrícula que não existe e senha errada:
# se fossem diferentes, daria para descobrir quais matrículas existem.
CREDENCIAL_INVALIDA = "Matrícula ou senha inválida."


class ControleAcesso:
    # Construtor: começa sem usuários e sem ninguém logado
    def __init__(self):
        self.usuarios = []
        self.sessoes = {}          # token → matrícula de quem está logado

    # Devolve o Usuario com essa matrícula, ou None
    def buscar(self, matricula):
        for u in self.usuarios:
            if u.matricula == matricula:
                return u
        return None

    # Guarda um usuário novo; False se a matrícula já existe
    def cadastrar(self, usuario):
        achado = self.buscar(usuario.matricula)
        if achado is not None:
            return False
        self.usuarios.append(usuario)
        return True

    # Confere matrícula e senha; devolve um token, ou None se não deu
    def entrar(self, matricula, senha):
        u = self.buscar(matricula)
        if u is None or not u.conferir_senha(senha):
            return None
        if u.situacao != "ativo":
            return None
        token = secrets.token_hex(16)      # um texto aleatório, difícil de adivinhar
        self.sessoes[token] = u.matricula
        return token

    # Devolve o Usuario dono do token, ou None se o token não vale
    def usuario_logado(self, token):
        matricula = self.sessoes.get(token)
        if matricula is None:
            return None
        return self.buscar(matricula)

    # Sai do sistema: o token deixa de valer
    def sair(self, token):
        if token in self.sessoes:
            del self.sessoes[token]
            return True
        return False

    # Só quem tem a permissão "mudar_papeis" troca os papéis de alguém.
    # Devolve None se deu certo, ou o motivo da recusa.
    def mudar_papeis(self, quem, matricula, papeis):
        if not quem.pode("mudar_papeis"):
            return "Você não tem permissão para mudar papéis."
        alvo = self.buscar(matricula)
        if alvo is None:
            return "Usuário não encontrado."
        if len(papeis) == 0:
            return "Escolha pelo menos um papel."
        for p in papeis:
            if p not in papeis_validos():
                return "Papel inválido: " + p
        alvo.papeis = papeis
        return None
