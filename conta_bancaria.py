class ContaBancaria:

    def __init__(self):
        self.titular = ""
        self.numero_conta = ""
        self.saldo = 0.0

    def set_titular(self, titular):
        self.titular = titular

    def get_titular(self):
        return self.titular

    def set_numero_conta(self, numero):
        self.numero_conta = numero

    def get_numero_conta(self):
        return self.numero_conta

    def set_saldo(self, saldo):
        self.saldo = saldo

    def get_saldo(self):
        return self.saldo

    def depositar(self, valor):
        if valor > 0:
            self.saldo = self.saldo + valor

    def sacar(self, valor):
        if valor > 0 and self.saldo >= valor:
            self.saldo = self.saldo - valor

