def calcular_nomina_quincenal():
    print("\n--- Calculadora de Nómina Quincenal ---")
    AUXILIO_TRANSPORTE_MENSUAL_BASE = 162000    
    UMBRAL_AUXILIO_TRANSPORTE = 2600000 

    while True:
        try:
            sueldo_mensual_str = input("Por favor, introduce el sueldo mensual bruto del empleado: ")
            sueldo_mensual = float(sueldo_mensual_str)

            if sueldo_mensual < 0:
                raise ValueError("El sueldo mensual no puede ser negativo.")

            pago_quincenal = sueldo_mensual / 2

            auxilio_transporte_quincenal = 0
            if sueldo_mensual < UMBRAL_AUXILIO_TRANSPORTE:
                auxilio_transporte_quincenal = AUXILIO_TRANSPORTE_MENSUAL_BASE / 2
                print(f"El empleado es elegible para auxilio de transporte (sueldo {sueldo_mensual:,.2f} < umbral {UMBRAL_AUXILIO_TRANSPORTE:,.2f}).")
            else:
                print(f"El empleado no es elegible para auxilio de transporte (sueldo {sueldo_mensual:,.2f} >= umbral {UMBRAL_AUXILIO_TRANSPORTE:,.2f}).")

            total_a_pagar_quincenal = pago_quincenal + auxilio_transporte_quincenal

            print(f"\n--- Resumen de Nómina Quincenal ---")
            print(f"Sueldo mensual ingresado: {sueldo_mensual:,.2f}")
            print(f"Pago por 15 días trabajados: {pago_quincenal:,.2f}")
            print(f"Auxilio de transporte quincenal: {auxilio_transporte_quincenal:,.2f}")
            print(f"Total a pagar por la quincena: {total_a_pagar_quincenal:,.2f} 🎉")
            return total_a_pagar_quincenal

        except ValueError as e:
            print(f"¡Error de entrada!  {e}. Por favor, introduce un número válido para el sueldo.")
        except Exception as e:
            print(f"¡Ocurrió un error inesperado!  {e}")

calcular_nomina_quincenal()