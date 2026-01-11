from datetime import datetime
import re

menu = """

>>>>Menu<<<<

[d] Depositar
[s] Sacar
[e] Extrato
[a] Cadastrar Cliente
[w] Criar conta para Cliente (passa o cpf)
[c] Listar contas
[f] Listar clientes
[q] Sair

=> """

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3

customers = []
accounts = [] 


def format_validation(customer):
    error_accumulator = ""
    regex_address = r'^[a-zA-Z\s]+,\s\d+\s-\s[a-zA-Z\s]+-\s[a-zA-Z\s]+/[A-Z]{2}$'
    regex_document = r'^\d{11}$'

    if (re.match(regex_document, customer["cpf"]) == None):
        error_accumulator = "\nCPF precisa ter 11 digitos"    
    
    if not customer["nome"].isalpha():
        error_accumulator = error_accumulator + "\nNome precisa ser somente letras"

    try: 
        datetime.strptime(customer["data-de-nascimento"], "%d/%m/%Y")
    except ValueError:
        error_accumulator = error_accumulator + "\nData de nascimento deve ter o formato dia/mes/ano e ser válida"    

    if (re.match(regex_address, customer["endereco"]) == None):
        error_accumulator = error_accumulator + "\nFormato do endereço precisa ser assim: Logradouro, numero - Bairro - Cidade/Sigla Estado"    

    if (len(error_accumulator) > 0):
        print(error_accumulator);
        return False
    
    return True

def register_customer(customer):
    if(format_validation(customer)):
        has_customer, client = customer_exist(customer["cpf"])
        
        if has_customer: 
            print("Cliente já esta cadastrado.") 
        else:    
            customers.append(customer)
            print("Cliente cadastrado com sucesso")

def register_account(document):
    has_customer, client = customer_exist(document)
            
    if has_customer: 
        accounts.append({"agenda":"0001", "numero_conta": len(accounts)+1, "usuario": client})
        print("Conta cadastrada")
    else:
        print("Cliente não existe")

def customer_exist(document):
    for customer in customers:
        if (customer["cpf"] == document):
            return True, customer
    return False, document        

def show_format_customers():
    for item in customers:
        print(f"Nome = {item["nome"]}\nData de Nascimento = {item["data-de-nascimento"]}\nDocumento = {item["cpf"]}\nEndereço = {item["endereco"]}\n")        

def show_format_accounts():

    for item in accounts:
        print(item)
        print(f"Agenda = {item["agenda"]}\nNumero da conta = {item["numero_conta"]}")
        print(f"Nome = {item["usuario"]["nome"]}\nData de Nascimento = {item["usuario"]["data-de-nascimento"]}\nDocumento = {item["usuario"]["cpf"]}\nEndereço = {item["usuario"]["endereco"]}\n")        
        

def deposits_money(valor,  saldo, extrato, /):
    if valor > 0:
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"
        return saldo, extrato
    else:
        print("Operação falhou! O valor informado é inválido.")    

def withdraw_money(*,valor, saldo, extrato, limite, numero_saques, LIMITE_SAQUES):
    excedeu_saldo = valor > saldo

    excedeu_limite = valor > limite

    excedeu_saques = numero_saques >= LIMITE_SAQUES

    if excedeu_saldo:
        print("Operação falhou! Você não tem saldo suficiente.")

    elif excedeu_limite:
        print("Operação falhou! O valor do saque excede o limite.")

    elif excedeu_saques:
        print("Operação falhou! Número máximo de saques excedido.")

    elif valor > 0:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1
        return saldo, extrato, numero_saques

    else:
        print("Operação falhou! O valor informado é inválido.")

def bank_statement(saldo,/, *,extrato):
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")

while True:

    opcao = input(menu)

    if opcao == "d":
        valor = float(input("Informe o valor do depósito: "))
        saldo, extrato = deposits_money(valor, saldo, extrato)

    elif opcao == "s":
        valor = float(input("Informe o valor do saque: "))
        saldo, extrato, numero_saques = withdraw_money(valor=valor, saldo=saldo, extrato=extrato, limite=limite, numero_saques=numero_saques, LIMITE_SAQUES=LIMITE_SAQUES)

    elif opcao == "e":
        bank_statement(saldo, extrato=extrato)

    elif opcao == "a":
        name = input("Informe o nome: ")
        date_bird = input("Informe a data de nascimento: ")
        document_cpf = input("Informe o documento cpf: ")
        addree = input("Informe endereço: [formato -> Logradouro, numero - Bairro - Cidade/Sigla Estado] ")
        register_customer({"nome": name, "data-de-nascimento": date_bird, "cpf": document_cpf, "endereco": addree})
    elif opcao == "w":
        document_cpf = input("Informe o documento cpf: ")
        register_account(document_cpf)   
    elif opcao == "c":
        print(f"Total de contas no banco: {len(accounts)}\n\n")
        print(f"Lista de contas: \n")
        show_format_accounts()
    elif opcao == "f":
        print(f"Total de cliente no banco: {len(customers)}\n\n")
        print(f"Lista de clientes: \n")
        show_format_customers()
    elif opcao == "q":
        break

    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")