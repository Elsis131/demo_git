class cuenta:
    def __init__(self, titular, nro_de_cuenta, monto,):
        self.__titular = titular 
        self.__nro_de_cuenta = nro_de_cuenta 
        self.__monto = monto 
        
    def get_titular(self):
        return self.__titular
    def get_monto(self):
        return self.__monto
    def get_nro_de_cuenta(self):
        return self.__nro_de_cuenta
    
    
    def __str__(self):
        return f"Cuenta(titular={self.__titular}, nro_de_cuenta={self.__nro_de_cuenta}, monto={self.__monto})"
    def __len__(self):
        return len(self.__titular) + len(str(self.__nro_de_cuenta)) + len(str(self.__monto))

    def mostrar(self):
        print(f"Titular: {self.__titular}, Nro de Cuenta: {self.__nro_de_cuenta}, Monto: {self.__monto}")

    def depositar(self, monto):
        if monto > 0:
            self.__monto += monto
            print(f"Depósito exitoso. Nuevo saldo: {self.__monto}")
        else:
            print("Monto de depósito inválido.")

    def retirar(self, monto):
        if 0 < monto <= self.__monto:
            self.__monto -= monto
            print(f"Retiro exitoso. Nuevo saldo: {self.__monto}")
        else:
            print("Monto de retiro inválido o saldo insuficiente.")
            
    def set_monto(self, monto):
     if monto >= 0:
        self.__monto = monto
     else:
         print("No se puede ingresar un monto negativo.")