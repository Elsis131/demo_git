class Estudiante:
    def __init__(self, nombre, edad, grado):
        self.__nombre = nombre
        self.__edad = edad
        self.__grado = grado
    
    #se define el metodo estudiar y se muestra que el #estudiante esta estudiando
    def estudiar(self):
        print("estudiando...")
    
    def get_nombre(self):
        return self.__nombre
            
    def get_edad(self):
        return self.__edad
            
    def get_grado(self):
        return self.__grado
    
    def __str__(self):
        return f"Estudiante: {self.__nombre}, Edad: {self.__edad}, Grado: {self.__grado}"

#estudiante1 =Estudiante ("Pepe", 27, 5)
#estudiante2 = Estudiante ("Ana", 22, 3)

#Datos que ingresa el usuario para crear un estudiante
nombre=input('ingrese su nombre: ') 
edad=input('ingrese su edad: ')
grado=input('ingrese su grado: ')

estudiante = Estudiante(nombre, edad, grado) #aca se uestra el estudiante que creo el usuario


print(f"""
Datos del estudiante:
Nombre: {estudiante.get_nombre()} 
Edad: {estudiante.get_edad()} 
Grado: {estudiante.get_grado()} 
""")
estudiar = input()
#Esto hace que si el usuario ingresa "estudiar" se muestre el mensaje de que esta estudiando indistintamente si el etudiante puso "Estudiante" o "estudiante"
while True: #sirve para que nos dé mas intentos
    if (estudiar.lower() == "estudiar"): 
        estudiante.estudiar()  #llama al metodo estudiar del objeto estudiante
    
# comandos para mostrar que el estudiante esta creado y sus datos
#def estudiando(self):
 #   print(f"El estudiante1 {self.__nombre} esta estudiando")
    
  #  estudiante1.estudiando ()

   # print(estudiante1.__nombre)