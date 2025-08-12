#sofi
from objeto import Impresora

def mostrar_menu():
    print("\n--- Menú de la Impresora ---")
    print("1. Encender impresora")
    print("2. Apagar impresora")
    print("3. Agregar documento a la cola")
    print("4. Imprimir documento")
    print("5. Ver estado de la impresora")
    print("6. Cambiar tipo de tinta (color o B/N)")
    print("0. Salir")
    print("10. Salir")
    
def main():
    impresora = Impresora("HP", "DeskJet 2700", 10)

    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            print(impresora.encender())
        elif opcion == "2":
            print(impresora.apagar())
        elif opcion == "3":
            doc = input("Nombre del documento: ")
            print(impresora.agregar_documento(doc))
        elif opcion == "4":
            print(impresora.imprimir())
        elif opcion == "5":
            print(impresora)
        elif opcion == "6":
            nuevo_tipo = input("Ingresá el nuevo tipo de tinta (color o BN): ").strip().lower()
            if nuevo_tipo in ["color", "BN"]:
                impresora._Impresora__tipo_tinta = nuevo_tipo  # Acceso directo (o podés hacer un setter si querés algo más limpio)
                print(f"Tipo de tinta cambiado a: {nuevo_tipo}")
            else:
                print("Tipo no válido. Usá 'color' o 'B/N'.")
        elif opcion == "0":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida.")
#lu
if __name__ == "__main__":
    main()

