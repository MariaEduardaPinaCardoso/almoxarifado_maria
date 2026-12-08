
# usuario.py — classe Usuario
# Guarda os dados do usuário e controla suas permissões.

import hashlib
import secrets
from usuarios.papeis import PERMISSOES


class Usuario:

    # Construtor
    def __init__(self, matricula, nome, senha, papeis, supervisor=None):
        self.matricula = matricula
        self.nome = nome
        self.papeis = papeis
        self.supervisor = supervisor
        self.situacao = "ativo"

        # A senha é armazenada como hash
        self._sal = secrets.token_hex(8)
        self._senha_hash = self._resumir(senha)

    # Transforma a senha em um resumo
    def _resumir(self, senha):
        texto = (self._sal + senha).encode("utf-8")
        return hashlib.sha256(texto).hexdigest()

    # Confere se a senha está correta
    def conferir_senha(self, senha):
        return self._resumir(senha) == self._senha_hash

    # Verifica se o usuário possui determinado papel
    def tem_papel(self, papel):
        return papel in self.papeis

    # Verifica se o usuário pode realizar uma ação
    def pode(self, permissao):

        if self.situacao != "ativo":
            return False

        for papel in self.papeis:
            if permissao in PERMISSOES.get(papel, []):
                return True

        return False

    # Retorna todas as permissões sem repetir
    def permissoes(self):

        lista = []

        for papel in self.papeis:
            for permissao in PERMISSOES.get(papel, []):
                if permissao not in lista:
                    lista.append(permissao)

        return lista

    # Troca a senha somente se a senha atual estiver correta
    def trocar_senha(self, atual, nova):

        if self.conferir_senha(atual):
            self._senha_hash = self._resumir(nova)
            return True

        return False

    # Retorna os dados do usuário em formato de dicionário
    def para_dicionario(self):

        return {
            "matricula": self.matricula,
            "nome": self.nome,
            "papeis": self.papeis,
            "permissoes": self.permissoes(),
            "supervisor": self.supervisor,
            "situacao": self.situacao
        }
