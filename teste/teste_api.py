
# testes/teste_api.py
# Testa a API como se fosse o sistema front-end

from fastapi.testclient import TestClient
from main import app

# Cria um cliente para testar a API
api = TestClient(app)


# Faz login e devolve o cabeçalho com o token
def entrar(matricula):
    resposta = api.post(
        "/auth/login",
        json={
            "matricula": matricula,
            "senha": "senai123"
        }
    )

    return {
        "Authorization": "Bearer " + resposta.json()["token"]
    }


# Verifica se a API está funcionando
print("Saúde:", api.get("/saude").json())


# Testa o login
print("=== Login ===")

r = api.post(
    "/auth/login",
    json={
        "matricula": "1001",
        "senha": "errada"
    }
)

print(r.status_code, r.json())


# Faz login dos usuários
ana = entrar("1001")
bruno = entrar("1002")
carla = entrar("1003")

# Verifica o usuário logado
print(api.get("/auth/eu", headers=ana).json()["nome"])

# Testa acesso sem token
print("Sem token:", api.get("/produtos").status_code)


# Testa entrada e saída de produtos
print("=== Estoque ===")

# Ana não tem permissão para movimentar o estoque
r = api.post(
    "/produtos/P002/entrada",
    json={"quantidade": 5},
    headers=ana
)

print("Ana dá entrada:", r.status_code)


# Carla tem permissão para movimentar o estoque
r = api.post(
    "/produtos/P002/entrada",
    json={"quantidade": 5},
    headers=carla
)

print("Carla dá entrada:", r.status_code, r.json()["quantidade"])


# Testa saída sem saldo suficiente
r = api.post(
    "/produtos/P003/saida",
    json={"quantidade": 1},
    headers=carla
)

print("Saída sem saldo:", r.status_code, r.json()["detail"])


# Testa as solicitações
print("=== Solicitação ===")

# Ana abre uma solicitação
r = api.post(
    "/pedidos",
    json={
        "itens": [
            {
                "codigo": "P003",
                "quantidade": 10
            }
        ]
    },
    headers=ana
)

print("Ana abre:", r.status_code, r.json()["numero"], r.json()["status"])


# Carla tenta aprovar a solicitação
r = api.patch(
    "/pedidos/2026-0001/aprovar",
    headers=carla
)

print("Carla aprova:", r.status_code, r.json()["detail"])


# Bruno aprova a solicitação
r = api.patch(
    "/pedidos/2026-0001/aprovar",
    headers=bruno
)

print("Bruno aprova:", r.status_code, r.json()["status"])


# Carla avança a solicitação
r = api.patch(
    "/pedidos/2026-0001/avancar",
    headers=carla
)

print("Carla avança:", r.status_code, r.json()["status"])


# Testa uma solicitação que não existe
r = api.get(
    "/pedidos/2026-0099",
    headers=ana
)

print("Pedido que não existe:", r.status_code)
