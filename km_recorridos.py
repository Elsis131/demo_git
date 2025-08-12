#Crea una clase vehículo que permita llevar el kilometraje
#recorrido. Agrega atributos para definir color, marca, modelo y patente del vehículo
#y métodos para: 1- conducir el auto (debe aceptar la cantidad de kilómetros y
#sumarlo al kilometraje recorrido) y 2- muestre en pantalla los datos del vehículo y el
#correspondiente kilometraje. Además, escribe una aplicación de consola que permita
#al usuario conducir varios kilómetros y mostrar el kilometraje actual hasta que
#decida detenerse. Al finalizar deberá mostrar los datos del vehículo y el kilometraje
#recorrido.
class Vehículo:
    def __init__ (self, modelo, marca, color, patente, km=0):
        self.__modelo = modelo
        self.__marca = marca
        self.__color = color
        self.__patente = patente
        self.__km = 0
        
        self.get_modelo = modelo
        self.get_marca = marca
        self.get_color = color
        self.get_patente = patente
        self.get_km = km
        
    def conducir_auto (self,km):
        
        if km > 0:
            self.__km += km
            
            print ("Estas recorriendo {km} kilometros")
            
        else: 
            print ("Error, no se puede ingresar valores negativos")
    def mostrar_datos(self):
        
        print(f"\nDatos del vehículo:")
        print(f"Modelo: {self.__modelo}")
        print(f"Marca: {self.__marca}")
        print(f"Color: {self.__color}")
        print(f"Patente: {self.__patente}")
        print(f"Kilometraje recorrido: {self.__km} km")
        
        
        modelo=input("Ingrese el modelo del auto: ")
        marca=input("ingrese la marca del auto: ")
        color=input("Ingrese el color del auto: ")
        patente=input("Ingrese la patente del auto: ")
        km_recorridos = int(input("Ingrese la cantidad de kilometros recorridos: "))
    
    def __str__(self):
        return f"Vehículo(modelo={self.__modelo}, marca={self.__marca}, color={self.__color}, patente={self.__patente}, km={self.__km})"
    def menu ():
        modelo = input("Ingrese el modelo del auto: ")
        marca = input("Ingrese la marca del auto: ")
        color = input("Ingrese el color del auto: ")
        patente = input("Ingrese la patente del auto: ")
        
        auto = Vehículo(modelo, marca, color, patente)
        
        while True:
            print("\n¿Qué desea hacer?")
            print("1. Conducir el auto")
            print("2. Mostrar datos del vehículo")
            print("3. Salir")
            
        

    
    



#def __add__ (self, km):
 #       self.__km += km
  #      return self.__km
    #print(f"Nuevo km ingresado {self.__km}")
    
    
        
    
        
        