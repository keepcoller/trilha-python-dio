menu = """

[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair

=> """

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
limite_saques = 3

while True:

    opcao = input(menu)
    #Se escolher a opção depósito#
    if opcao == "d":
        valor = float(input("informe o valor do depósito: "))
        if valor > 0:
            saldo += valor
            extrato += f"Depósito: R$ {valor:.2f}\n"
        else:
            print('Valor Inválido para depósito. Depósito somente aceite valores positivos e maiores que zero')    
    # Se escolher a opção saque#
    elif opcao == "s":
        
        valor = float(input("Informe o valor do saque: "))
        
        excedeu_saldo = valor > saldo

        excedeu_limite = valor > limite

        excedeu_saques = numero_saques >= limite_saques

        if excedeu_saldo:
            print("Não será possível sacar dinheiro por falta de saldo")
        elif excedeu_limite:
            print(f"Não será possível sacar dinheiro. Valor exdeu o limite  por saquede R$ {limite: .2f}") 
        elif excedeu_saques:
            print("Não será possível sacar dinheiro. Limite de 3 saques atingido") 

        elif valor > 0:
            saldo -= valor
            extrato += f"Saque: R$ {valor:.2f}\n"
            numero_saques += 1

        else:
            print("Operação falhou! O valor informado é inválido.")
        

    elif opcao == "e":
        print("\n================ EXTRATO ================")
        print("Não foram realizadas movimentações." if not extrato else extrato)
        print(f"\nSaldo: R$ {saldo:.2f}")
        print("==========================================")

    elif opcao == "q":
        break

    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")
