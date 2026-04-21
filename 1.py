#Primer punto taller
#Ivan Daniel Obregon Cuellar 
#17/04/2026
#Logica de Programacion
def validar_email_principiante(email):
    print(f"Intentando validar: {email}")
    try:
        if '@' not in email:
            raise ValueError("El email necesita un '@' para ser válido. ¡Falta!")
        
        if email.count('@') > 1:
            raise ValueError("¡Ups! Hay más de una '@' en el email. Solo debe haber una.")

        partes = email.split('@')
        nombre_usuario = partes[0]
        dominio = partes[1]

        if not nombre_usuario:
            raise ValueError("El nombre de usuario no puede estar vacío antes de la '@'.")

        if not dominio:
            raise ValueError("El dominio no puede estar vacío después de la '@'.")

        if '.' not in dominio:
            raise ValueError("Al dominio le falta un '.' (como en '.com' o '.org').")

        if email.startswith('@') or email.startswith('.'):
            raise ValueError("El email no puede empezar con '@' o '.'. ¡Mal inicio!")
            
        if email.endswith('@') or email.endswith('.'):
            raise ValueError("El email no puede terminar con '@' o '.'. ¡Mal final!")

        
        print("El email parece ser válido. ")
        return True

    except ValueError as e:
        print(f"¡Error de validación!  {e}")
        return False
    except Exception as e:
        
        print(f"¡Ocurrió un error inesperado! {e}")
        return False

print("\n--- ¡Vamos a validar tu correo! ---")
email_del_usuario = input("Por favor, introduce tu correo electrónico para validarlo: ")

validar_email_principiante(email_del_usuario)    