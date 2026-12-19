# Taller Semana 3 - Programación Orientada a Objetos
# Archivo principal: creación y uso de objetos de la clase Mascota

from mascota import Mascota


def main():
    """Crea objetos de la clase Mascota y ejecuta sus métodos."""
    print("=== GESTIÓN DE MASCOTAS (PROGRAMACIÓN ORIENTADA A OBJETOS) ===")

    # Creación de al menos dos objetos diferentes
    mascota1 = Mascota("Max", "Perro", 3)
    mascota2 = Mascota("Luna", "Gato", 2)

    # Uso de los métodos del primer objeto
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    # Uso de los métodos del segundo objeto
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()


# Punto de entrada del programa
if __name__ == "__main__":
    main()