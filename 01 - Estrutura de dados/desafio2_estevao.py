menu = """

[d] Depositar
[s] Sacar
[e] Extrato
[u] Novo usuario
[c] Nova conta
[q] Sair

=> """
saldo = 0
limite = 500
extrato = ""
numero_saques = 0
limite_saques = 3
usuarios = []
contas = []
agencia = "0001"
numero_conta = 1

def sacar(*,saldo, valor, extrato, limite, numero_saques, limite_saques):   
    excedeu_saldo = valor > saldo
    
    excedeu_limite = valor > limite
    
    excedeu_saques = numero_saques >= limite_saques
    
    if excedeu_saldo:
        print("Não será possível sacar dinheiro por falta de saldo")
    elif excedeu_limite:
        print(f"Não será possível sacar dinheiro. Valor excedeu o limite de R$ {limite:.2f}")
    elif excedeu_saques:
        print("Não será possível sacar dinheiro. Limite de 3 saques atingido")
    elif valor > 0:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1
    else:
        print("Operação falhou! O valor informado é inválido.")
    
    return saldo, extrato
    

def depositar(saldo, valor, extrato, /):
    if valor > 0:
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"
    else:
        print('Valor Inválido para depósito. Depósito somente aceite valores positivos e maiores que zero')
    return saldo, extrato

def exibir_extrato(extrato,/, *, saldo):
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")

def criar_usuario(usuarios):
    cpf = input("Informe o CPF (somente número): ")
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print("\nJá existe usuário com esse CPF!")
        return

    nome = input("Informe o nome completo: ")
    data_nascimento = input("Informe a data de nascimento (dd/mm/aaaa): ")
    endereco = input("Informe o endereço (logradouro, nro - bairro - cidade/sigla estado): ")

    usuarios.append({"nome": nome, "data_nascimento": data_nascimento, "cpf": cpf, "endereco": endereco})

def filtrar_usuario(cpf, usuarios):
    usuarios_filtrados = [usuario for usuario in usuarios if usuario["cpf"] == cpf]
    return usuarios_filtrados[0] if usuarios_filtrados else None

def criar_conta(agencia, numero_conta, usuarios):
    cpf = input("Informe o CPF do usuário: ")
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print("\nConta criada com sucesso!")
        return {"agencia": agencia, "numero_conta": numero_conta, "usuario": usuario}

    print("\nUsuário não encontrado, fluxo de criação de conta encerrado!")

while True:

    opcao = input(menu)
    #Se escolher a opção depósito#
    if opcao == "d":
        valor = float(input("informe o valor do depósito: "))

        saldo, extrato = depositar(saldo, valor, extrato)   
    # Se escolher a opção saque#
    elif opcao == "s":
        
        valor = float(input("Informe o valor do saque: "))
        saldo, extrato = sacar(saldo = saldo, valor = valor, extrato = extrato, limite = limite, numero_saques = numero_saques, limite_saques = limite_saques)
        

    elif opcao == "e":
        exibir_extrato(extrato, saldo = saldo)
    elif opcao == "u":
        criar_usuario(usuarios)
    
        print("Usuário criado com sucesso!")    

    elif opcao == "c":
        conta = criar_conta(agencia, numero_conta, usuarios)
        if conta:
            contas.append(conta)
        
        
        print("Criar conta")    

    elif opcao == "q":
        break

    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")
