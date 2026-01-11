from abc import ABC, abstractmethod
import textwrap

class Historico():
	def adicionar_transacao(self,transacao):
		pass

class Conta():
	def __init__(self, saldo, numero, agencia, cliente, historico):
		self._saldo = saldo
		self._numero = numero
		self._agencia = agencia
		self._cliente = cliente
		self._historico = historico

	def saldo(self):
		pass #return float

	@classmethod
	def nova_conta(self, cliente, numero):
		pass #return Conta

	def sacar(self, valor):
		pass #return bool

	def depositar(self, valor):
		pass #return bool

class ContaCorrente(Conta):
	def __init__(self, limite, limite_saques, **kw):
		self._limite = limite
		self._limite_saques = limite_saques
		super().__init__(**kw)

class Transacao(ABC):
	@abstractmethod
	def registrar(self, conta):
		pass

class Deposito(Transacao):
	def __init__(self, valor):
		self._valor = valor

	def registrar(self):
		pass

class Saque(Transacao):
	def __init__(self, valor):
		self._valor = valor

	def registrar(self):
		pass

class Cliente():
	def __init__(self, endereco, contas):
		self._endereco = endereco
		self._contas = contas

	def realizar_transacao(self, conta, transacao):
		pass

	def adicionar_conta(self, conta):
		pass

class PessoaFísica(Cliente):
	def __init__(self, cpf, nome, data_nascimento, **kw):
		self._cpf = cpf
		self._nome = nome
		self._data_nascimento = data_nascimento
		super().__init__(**kw)


def menu():
    menu = """\n
    ================ MENU ================
    [d]\tDepositar
    [s]\tSacar
    [e]\tExtrato
    [nc]\tNova conta
    [lc]\tListar contas
    [nu]\tNovo usuário
    [q]\tSair
    => """
    return input(textwrap.dedent(menu))

def main():
    LIMITE_SAQUES = 3
    AGENCIA = "0001"

    saldo = 0
    limite = 500
    extrato = ""
    numero_saques = 0
    usuarios = []
    contas = []

    while True:
        opcao = menu()

        if opcao == "d":
            valor = float(input("Informe o valor do depósito: "))

            saldo, extrato = depositar(saldo, valor, extrato)

        elif opcao == "s":
            valor = float(input("Informe o valor do saque: "))

            saldo, extrato = sacar(
                saldo=saldo,
                valor=valor,
                extrato=extrato,
                limite=limite,
                numero_saques=numero_saques,
                limite_saques=LIMITE_SAQUES,
            )

        elif opcao == "e":
            exibir_extrato(saldo, extrato=extrato)

        elif opcao == "nu":
            criar_usuario(usuarios)

        elif opcao == "nc":
            numero_conta = len(contas) + 1
            conta = criar_conta(AGENCIA, numero_conta, usuarios)

            if conta:
                contas.append(conta)

        elif opcao == "lc":
            listar_contas(contas)

        elif opcao == "q":
            break

        else:
            print("Operação inválida, por favor selecione novamente a operação desejada.")

main()
