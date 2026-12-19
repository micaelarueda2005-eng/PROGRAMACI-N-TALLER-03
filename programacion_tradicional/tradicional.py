# Taller Semana 3 - Programación Tradicional
# Sistema básico de gestión de mascotas utilizando funciones y variables (sin clases ni objetos)

def registrar_mascota():
    """Solicita por teclado los datos básicos de una mascota y los retorna."""
    print("=== REGISTRO DE MASCOTA (PROGRAMACIÓN TRADICIONAL) ===")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota (ej. Perro, Gato): ")
    edad = input("Ingrese la edad de la mascota (en años): ")
    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    """Recibe los datos de la mascota y los muestra de forma organizada."""
    print("\n=== INFORMACIÓN REGISTRADA ===")
    print(f"Nombre : {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad   : {edad} año(s)")


def main():
    """Función principal que coordina el flujo del programa."""
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)


# Punto de entrada del programa
if __name__ == "__main__":
    main()