# Taller Semana 3 - Programación Orientada a Objetos
# Definición de la clase Mascota

class Mascota:
    """Representa a una mascota con sus datos básicos y comportamientos."""

    def __init__(self, nombre, especie, edad):
        # Atributos de la clase
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra la información registrada de la mascota."""
        print("\n=== INFORMACIÓN DE LA MASCOTA ===")
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} año(s)")

    def hacer_sonido(self):
        """Emite un sonido característico según la especie de la mascota."""
        especie_lower = self.especie.lower()
        if especie_lower == "perro":
            print(f"{self.nombre} dice: ¡Guau, guau!")
        elif especie_lower == "gato":
            print(f"{self.nombre} dice: ¡Miau, miau!")
        elif especie_lower in ("ave", "loro", "pajaro", "pájaro"):
            print(f"{self.nombre} dice: ¡Pío, pío!")
        else:
            print(f"{self.nombre} emite un sonido característico de su especie ({self.especie}).")