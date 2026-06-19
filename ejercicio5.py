def mostrar_archivo_mayusculas(nombre_archivo):
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                print(linea.upper(), end="")
    except FileNotFoundError:
        print("No se encontró el archivo.")
    except Exception as e:
        print(f"Error: {e}")


nombre = input("Ingrese el nombre del archivo: ")
mostrar_archivo_mayusculas(nombre)