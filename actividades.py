# Actividad 1: Clase Libro
class Libro:
    def __init__(self, titulo, autor, paginas):
        self.__titulo = titulo
        self.__autor = autor
        self.__paginas = paginas
        
    
    
    
            

# Tarea:
# 1. Agrega un método get_titulo() para obtener el título del libro
# 2. Agrega un método leer_paginas() que reciba un número de páginas y muestre "Leyendo X páginas de [título]"
# 3. Pide al usuario título, autor y páginas con input()
# 4. Crea un objeto Libro, imprime su título y simula leer 10 páginas

# Escribe tu código aquí

# Actividad 2: Clase Coche
class Coche:
    def __init__(self, marca, modelo, velocidad):
        self.__marca = marca
        self.__modelo = modelo
        self.__velocidad = velocidad

# Tarea:
# 1. Agrega un método acelerar() que aumente la velocidad en 10 y muestre "El [marca] [modelo] va a X km/h"
# 2. Agrega un método get_velocidad() para obtener la velocidad actual
# 3. Pide al usuario marca, modelo y velocidad inicial con input()
# 4. Crea un objeto Coche, acelera dos veces y muestra la velocidad final

# Escribe tu código aquí

# Actividad 3: Clase Mascota
class Mascota:
    def __init__(self, nombre, tipo, hambre):
        self.__nombre = nombre
        self.__tipo = tipo
        self.__hambre = hambre

# Tarea:
# 1. Agrega un método alimentar() que reduzca hambre en 1 (mínimo 0) y muestre "[nombre] ha sido alimentado"
# 2. Agrega un método get_hambre() para obtener el nivel de hambre
# 3. Pide al usuario nombre, tipo (ej. "perro", "gato") y hambre inicial (ej. 5) con input()
# 4. Crea un objeto Mascota, aliméntalo dos veces y muestra el nivel de hambre final

# Escribe tu código aquí

# Actividad 4: Clase CuentaBancaria
class CuentaBancaria:
    def __init__(self, titular, saldo):
        self.__titular = titular
        self.__saldo = saldo

# Tarea:
# 1. Agrega un método depositar() que reciba una cantidad, la sume al saldo y muestre "Nuevo saldo: X"
# 2. Agrega un método retirar() que reciba una cantidad, verifique si hay saldo suficiente y lo reste
# 3. Pide al usuario titular y saldo inicial con input()
# 4. Crea un objeto CuentaBancaria, haz un depósito de 50, un retiro de 20 y muestra el saldo final

# Escribe tu código aquí