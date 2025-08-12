class Vehículo:
    def __init__(self, modelo, marca, color, patente):
        self.__modelo = modelo
        self.__marca = marca
        self.__color = color
        self.__patente = patente
        self.__km = 0
        
    def conducir_auto(self, km):
        if km > 0:
            self.__km += km
            print(f"Estás recorriendo {km} kilómetros.")
        else: 
            print("Error, no se puede ingresar valores negativos.")
    
    def mostrar_datos(self):
        print("\nDatos del vehículo:")
        print(f"Modelo: {self.__modelo}")
        print(f"Marca: {self.__marca}")
        print(f"Color: {self.__color}")
        print(f"Patente: {self.__patente}")
        print(f"Kilometraje recorrido: {self.__km} km")
        
    def __str__(self):
        return f"Vehículo(modelo={self.__modelo}, marca={self.__marca}, color={self.__color}, patente={self.__patente}, km={self.__km})"


def menu():
    modelo = input("Ingrese el modelo del auto: ")
    marca = input("Ingrese la marca del auto: ")
    color = input("Ingrese el color del auto: ")
    patente = input("Ingrese la patente del auto: ")
    
    auto = Vehículo(modelo, marca, color, patente)
    
    while True:
        print("\n¿Qué quiere hacer?")
        print("1. Conducir el auto")
        print("2. Mostrar datos del vehículo")
        print("3. Salir")
        opcion = input("Seleccione una opción: ")
        
        if opcion == '1':
            try:
                km_recorridos = int(input("Ingrese la cantidad de kilómetros recorridos: "))
                auto.conducir_auto(km_recorridos)
            except ValueError:
                print("Por favor, ingrese un número válido.")
        elif opcion == '2':
            auto.mostrar_datos()
        elif opcion == '3':
            print("Saliendo...")
            break
        else:
            print("Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    menu()

