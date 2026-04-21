inventario_zapatos = [+
                      
                      
    {"talla": 40, "color": "negro", "tipo": "deportivo", "cantidad": 5},
    {"talla": 42, "color": "blanco", "tipo": "casual", "cantidad": 14},
    {"talla": 39, "color": "rojo", "tipo": "tacones", "cantidad": 2},
    {"talla": 41, "color": "negro", "tipo": "formal", "cantidad": 0}, 
    {"talla": 40, "color": "azul", "tipo": "deportivo", "cantidad": 10}
]

print("Inventario inicial de zapatos cargado.")
def verificar_disponibilidad_zapatos(talla, color, tipo):
    print(f"\nIntentando verificar: Talla {talla}, Color {color}, Tipo {tipo}")
    try:
        if not isinstance(talla, int) or talla <= 0:
            raise ValueError("La talla debe ser un número entero positivo. ¡Error!")
        if not isinstance(color, str) or not color.strip():
            raise ValueError("El color debe ser texto y no puede estar vacío.")
        if not isinstance(tipo, str) or not tipo.strip():
            raise ValueError("El tipo de zapato debe ser texto y no puede estar vacío.")
        
        encontrado = False
        for zapato in inventario_zapatos:
            if zapato['talla'] == talla and zapato['color'].lower() == color.lower() and zapato['tipo'].lower() == tipo.lower():
                if zapato['cantidad'] > 0:
                    print(f"¡Genial! Tenemos {zapato['cantidad']} pares de zapatos {tipo} {color} talla {talla}. 🎉")
                    encontrado = True
                    break
                else:
                    raise ValueError(f"¡Ups! Encontramos zapatos {tipo} {color} talla {talla}, pero no hay stock disponible. ")
        
        if not encontrado:
            raise ValueError("¡Lo siento! No encontramos ningún zapato con esas características en nuestro inventario. ")
            
        return True

    except ValueError as e:
        print(f"¡Error de verificación!  {e}")
        return False
    except Exception as e:
        print(f"¡Ocurrió un error inesperado al verificar!  {e}")
        return False