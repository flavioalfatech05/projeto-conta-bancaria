from codigo.conta_bancaria import *

def test_associar_titular():
    conta = ContaBancaria()
    conta.set_titular("Flavio")
    assert conta.get_titular() == "Flavio"

def test_associar_numero_da_conta():
    conta = ContaBancaria()
    conta.set_numero_conta("12345")
    assert conta.get_numero_conta() == "12345"

def test_deve_depositar():
    conta = ContaBancaria()
    conta.set_saldo(100)
    conta.depositar(70)
    assert conta.get_saldo() == 170

def test_nao_deve_depositar_valor_negativo():
    conta = ContaBancaria()
    conta.set_saldo(100)
    conta.depositar(-70)
    assert conta.get_saldo() == 100

def test_deve_sacar():
    conta = ContaBancaria()
    conta.set_saldo(200)
    conta.sacar(40)
    assert conta.get_saldo() == 160

def test_nao_sacar_sem_saldo():
    conta = ContaBancaria()
    conta.set_saldo(30)
    conta.sacar(50)
    assert conta.get_saldo() == 30