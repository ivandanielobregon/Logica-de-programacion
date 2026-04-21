def guardar_diez_palabras():
    print("\n--- Guardar Palabras en Archivo ---")
    palabras = []
    for i in range(1, 11):
        while True:
            palabra = input(f"Introduce la palabra número {i}: ")
            if palabra.strip(): 
                palabras.append(palabra)
                break
            else:
                print("¡Error! La palabra no puede estar vacía. Intenta de nuevo.")

    nombre_archivo = "palabras.txt"
    try:
        with open(nombre_archivo, "w", encoding="utf-8") as archivo:
            for p in palabras:
                archivo.write(p + "\n")
        print(f"\n¡Genial! Las diez palabras se han guardado exitosamente en '{nombre_archivo}'. 🎉")
    except IOError as e:
        print(f"¡Error al escribir en el archivo!  {e}")
    except Exception as e:
        print(f"¡Ocurrió un error inesperado! 50 {e}")

guardar_diez_palabras()