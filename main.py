menu = """
[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair

=> """

saldo = 0
LIMITE_SAQUE = 500
LIMITE_SAQUES = 3
numero_saques = 0
extrato = []


while True:

    opcao = input(menu)

    if opcao == "d":

        valor = float(input("Informe o valor do depósito: "))

        if valor > 0:
            saldo += valor
            extrato.append(f"Depósito: R$ {valor:.2f}")
        else:
            print("Operação falhou! O valor informado é inválido.")

    elif opcao == "s":

        valor = float(input("Informe o valor do saque: "))

        if valor <= 0:
            print("Operação falhou! O valor informado é inválido.")

        elif valor > saldo:
            print("Operação falhou! Você não tem saldo suficiente.")

        elif valor > LIMITE_SAQUE:
            print("Operação falhou! O valor do saque excede o limite.")

        elif numero_saques >= LIMITE_SAQUES:
            print("Operação falhou! Número máximo de saques excedido.")

        else:
            saldo -= valor
            extrato.append(f"Saque: R$ {valor:.2f}")
            numero_saques += 1

    elif opcao == "e":

        print("\n================ EXTRATO ================")

        if not extrato:
            print("Não foram realizadas movimentações.")
        else:
            print("\n".join(extrato))

        print(f"\nSaldo: R$ {saldo:.2f}")
        print("==========================================")

    elif opcao == "q":
        break

    else:
        print(
            "Operação inválida, "
            "por favor selecione novamente a operação desejada."
        )