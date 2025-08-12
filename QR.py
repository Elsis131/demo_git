import qrcode

# Función para generar un código QR
def generar_qr(datos, nombre_archivo="codigo_qr.png"):
    # Crear un objeto QRCode
    qr = qrcode.QRCode(
        version=1,  # Tamaño del QR (1 a 40, 1 es el más pequeño)
        error_correction=qrcode.constants.ERROR_CORRECT_L,  # Nivel de corrección de errores
        box_size=10,  # Tamaño de cada caja en píxeles
        border=4,  # Grosor del borde en cajas
    )
    
    # Añadir los datos al QR
    qr.add_data(datos)
    qr.make(fit=True)
    
    # Crear la imagen del QR
    imagen = qr.make_image(fill_color="black", back_color="white")
    
    # Guardar la imagen
    imagen.save(nombre_archivo)
    print(f"Código QR generado y guardado como '{nombre_archivo}'")

# Ejemplo de uso
if __name__ == "__main__":
    # Datos para el QR (puede ser un enlace, texto, etc.)
    datos = "https://www.ejemplo.com"
    generar_qr(datos, "mi_codigo_qr.png")