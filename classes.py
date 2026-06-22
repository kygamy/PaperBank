import json
import os

CAMINHO_JSON = os.path.join(
    os.path.dirname(__file__),
    "usuarios.json"
)

class PaperBank:
    """
    Cria uma conta bancária que permite fazer depósitos e saques
    """
    def __init__(self, id_usuario, n="", s=0):
        self.id = id_usuario
        self.nome = n
        self.saldo = s

    def gerarID (usuarios):
        if not usuarios:
            return 1
        return max(usuario.id for usuario in usuarios.values()) + 1

    def deposito(self, valor):
        self.saldo += valor

    def saque(self, valor):
        self.saldo -= valor


    def para_dict(self):
        return {
            "id": self.id, 
            "nome": self.nome,
            "saldo": self.saldo
        }

    @classmethod
    def de_dict(cls, dados):
        return cls(
            dados["id"],
            dados["nome"],
            dados["saldo"]
        )

    def __str__(self):
        return f"{self.id:03d}-{self.nome} | saldo: R${self.saldo:.2f}"
    
class Dados:
    """
    Salva os usuarios adicionados em um arquivos JSON
    """
    def salvar_usuarios(usuarios):
        dados = {}

        for id_usuario, usuario in usuarios.items():
            dados[str(id_usuario)] = usuario.para_dict()

        with open(CAMINHO_JSON, "w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, indent=4)


    def carregar_usuarios():
        try:
            with open(CAMINHO_JSON, "r", encoding="utf-8") as arquivo:
                dados = json.load(arquivo)

            usuarios = {}

            for id_usuario, dados_usuario in dados.items():
                usuarios[int(id_usuario)] = PaperBank.de_dict(dados_usuario)

            return usuarios

        except FileNotFoundError:
            return {}
