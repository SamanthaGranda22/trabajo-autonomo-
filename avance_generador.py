"""Avance inicial del generador de contraseñas.
Autora: Samantha Granda.
"""

import secrets
import string

LONGITUD_MINIMA = 15
LONGITUD_MAXIMA = 64


def main():
    print("GENERADOR DE CONTRASEÑAS - AVANCE INICIAL")
    print("Samantha Granda | Lógica de Programación")

    try:
        longitud = int(input("Ingresa la longitud de 15 a 64: "))

        # Revisar el rango antes de generar la contraseña.
        if LONGITUD_MINIMA <= longitud <= LONGITUD_MAXIMA:
            caracteres = string.ascii_letters + string.digits + "!@#$%&*+-=?_"
            contrasena = ""

            # Elegir un carácter por cada posición de la contraseña.
            for _ in range(longitud):
                contrasena += secrets.choice(caracteres)

            print("Contraseña generada: " + contrasena)
        else:
            print("La longitud debe estar entre 15 y 64.")

    except ValueError:
        print("Debes ingresar un número entero.")
    except (OSError, RuntimeError):
        print("No se pudo obtener azar seguro.")

    print("Programa finalizado.")


if __name__ == "__main__":
    main()
