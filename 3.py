from datetime import datetime

def calcular_edad():
    print("\n--- Calculadora de Edad ---")
    while True:
        fecha_str = input("Por favor, introduce tu fecha de nacimiento (formato AAAA-MM-DD, ej. 1990-07-25): ")
        try:
            fecha_nacimiento = datetime.strptime(fecha_str, "%Y-%m-%d")

            fecha_actual = datetime.now()

            if fecha_nacimiento > fecha_actual:
                raise ValueError("¡Ups! La fecha de nacimiento no puede ser en el futuro. Intenta de nuevo.")

            edad = fecha_actual.year - fecha_nacimiento.year

            cumpleanos_este_anyo = fecha_nacimiento.replace(year=fecha_actual.year)

            if fecha_actual < cumpleanos_este_anyo:
                edad -= 1

            print(f"¡Tienes {edad} años! ")

        except ValueError as e:
            print(f"¡Error de entrada!  {e}. Por favor, asegúrate de usar el formato AAAA-MM-DD.")
        except Exception as e:
            print(f"¡Ocurrió un error inesperado!  {e}")
calcular_edad()            