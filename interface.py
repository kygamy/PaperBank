from classes import PaperBank, Dados

usuarios = Dados.carregar_usuarios()
usuario_atual = None
print("-=" * 18, "Bem Vindo ao PaperBank", "-=" * 18)
while True:
    try:
        servico = int(
            input(
                f"o que deseja fazer?:       (Usuário atual: {usuario_atual})\n"
                " [1]Adicionar novo usuário\n"
                " [2]Consultar usuários\n"
                " [3]Selecionar usuário\n"
                " [4]Depositar dinheiro\n"
                " [5]Sacar dinheiro\n"
                " [6]Excluir usuário\n"
                " [7]Exit\n"
                "Selecione o numero correspondente ao serviço que deseja:"
            )
        )
        if not 1 <= servico <= 7:
            print("\n", "-=" * 8, "Por favor digite um numero valido!", "-=" * 8)

        if servico == 1:
            while True:
                nome = input("Digite o nome do usuário: ")

                if not nome.replace(" ", "").isalpha():
                    print("\n", "-=" * 8,"Nome inválido! Use apenas letras.", "-=" * 8)
                else:
                    id_usuario = PaperBank.gerarID(usuarios)
                    usuarios[id_usuario] = PaperBank(id_usuario, nome, 0)
                    Dados.salvar_usuarios(usuarios)
                    print(
                        "\n",
                        "-=" * 8,
                        f"Usuário {nome} criado com sucesso!",
                        "-=" * 8,
                        "\n",
                        )
                    break

        elif servico == 2:
            print("\n" + "-" * 30)
            print(f"{'ID':>3} | {'Usuário':<15} | {'Saldo':>5}")
            print("-" * 30)

            for usuario in usuarios.values():
                print(f"{usuario.id:03d} | {usuario.nome:<15} | R$ {usuario.saldo:>2.2f}")

            print("-" * 30)

        elif servico == 3:
            id_usuario = int(input("Digite o ID do usuário: "))
            if id_usuario in usuarios:
                usuario_atual = usuarios[id_usuario]
                print("\n", "-=" * 8, f"Usuário {id_usuario:03d} selecionado!", "-=" * 8, "\n")
            else:
                print("\n", "-=" * 8, "ID não encontrado! Tente consultar o ID do usuario desejado digitando [2]!", "-=" * 8, "\n")

        elif servico == 4:
            if usuario_atual is None:
                print("\n", "-=" * 8, "Selecione um usuário primeiro!", "-=" * 8, "\n")
                continue

            valor = float(input("Valor do depósito: "))
            usuario_atual.deposito(valor)
            Dados.salvar_usuarios(usuarios)

        elif servico == 5:
            if usuario_atual is None:
                print("\n", "-=" * 8, "Selecione um usuário primeiro!", "-=" * 8, "\n")
                continue
            valor = float(input("Valor do saque: "))
            if valor > usuario_atual.saldo:
                print("\n", "-=" * 8, "ERRO!!! SALDO INDISPONIVEL!", "-=" * 8, "\n")
                continue
            else:
                usuario_atual.saque(valor)
                Dados.salvar_usuarios(usuarios)

        elif servico == 6:
            if usuario_atual is None:
                print("\n", "-=" * 8, "Selecione um usuário primeiro!", "-=" * 8, "\n")
                continue
            confirm = input(
                f"Tem certeza que deseja excluir {usuario_atual.nome}?[S/N]:"
            ).upper()
            while True:
                if confirm == "S":
                    del usuarios[usuario_atual.id]
                    Dados.salvar_usuarios(usuarios)
                    print(
                        "\n",
                        "-=" * 8,
                        f"Usuário {usuario_atual.nome} foi excluido com sucesso!",
                        "-=" * 8,
                        "\n",
                    )
                    usuario_atual = None
                    break
                elif confirm == "N":
                    print("\n", "-=" * 8, "Usuário NÃO foi excluido!", "-=" * 8, "\n")
                    break
                else:
                    confirm = input("Por favor, digite S para SIM ou N para NÃO [S/N]:").upper()         
            continue

        if servico == 7:
            print(
                "\n", "-=" * 8, " Obrigado por usar nossos serviços :> ", "-=" * 8, "\n"
            )
            break

    except ValueError:
        print("\n", "-=" * 8, "Digite apenas números!", "-=" * 8)
