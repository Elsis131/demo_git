#sofi
class Impresora:
    def __init__(self, marca, modelo, velocidad_ppm, tipo_tinta="color"):
        self.__marca = marca
        self.__modelo = modelo
        self.__velocidad_ppm = velocidad_ppm  # Páginas por minuto
        self.__tipo_tinta = tipo_tinta.lower()  # color o blanco y negro
        self.__encendida = True  
        self.__cola_impresion = []
#lu
    def encender(self):
        if not self.__encendida:
            self.__encendida = True
            return "La impresora está encendida."
        return "La impresora ya estaba encendida."

    def apagar(self):
        if self.__encendida:
            self.__encendida = False
            return "La impresora está apagada."
        return "La impresora ya estaba apagada."

    def agregar_documento(self, documento):
        if self.__encendida:
            self.__cola_impresion.append(documento)
            return f"Documento '{documento}' agregado a la cola de impresión."
        return "La impresora está apagada. No se puede agregar documentos."

    def imprimir(self):
        if not self.__encendida:
            return "Error: la impresora está apagada."
        if not self.__cola_impresion:
            return "No hay documentos en la cola de impresión."
        documento = self.__cola_impresion.pop(0)
        return f"Imprimiendo '{documento}' a {self.__velocidad_ppm} páginas por minuto ({self.__tipo_tinta})."

    def __str__(self):
        estado = "encendida" if self.__encendida else "apagada"
        return f"Impresora {self.__marca} {self.__modelo}, tipo de impresión: {self.__tipo_tinta}, estado: {estado}"
