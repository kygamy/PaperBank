import json
import os

CAMINHO_JSON = os.path.join(
    os.path.dirname(__file__),
    "usuarios.json"
)

class PaperBank:
    def __init__(self, n="", s=0):
        self.nome = n
        self.saldo = s

    def deposito(self, valor):
        self.saldo += valor

    def saque(self, valor):
        self.saldo -= valor

    def para_dict(self):
        return {
            "nome": self.nome,
            "saldo": self.saldo
        }

    @classmethod
    def de_dict(cls, dados):
        return cls(
            dados["nome"],
            dados["saldo"]
        )

    def __str__(self):
        return f"{self.nome} | saldo: R${self.saldo:.2f}"
    
class Dados:
    def salvar_usuarios(usuarios):
        dados = {}

        for nome, usuario in usuarios.items():
            dados[nome] = usuario.para_dict()

        with open(CAMINHO_JSON, "w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, indent=4)


    def carregar_usuarios():
        try:
            with open(CAMINHO_JSON, "r", encoding="utf-8") as arquivo:
                dados = json.load(arquivo)

            usuarios = {}

            for nome, dados_usuario in dados.items():
                usuarios[nome] = PaperBank.de_dict(dados_usuario)

            return usuarios

        except FileNotFoundError:
            return {}
