# Taller Semana 3: Comparación entre Programación Tradicional y Programación Orientada a Objetos (POO)

## Datos de la estudiante
- **Nombre:** Josselyn Micaela Rueda Balcázar
- **Asignatura:** Programación Orientada a Objetos
- **Tema:** Comparación de paradigmas en Python (Programación Tradicional vs. POO)

---

## Descripción del proyecto
Este repositorio presenta la resolución de un mismo problema —el registro y visualización básica de mascotas— aplicando dos enfoques distintos en Python:

1. **Programación Tradicional (`programacion_tradicional/tradicional.py`):**
   - Implementa la solución utilizando únicamente funciones (`registrar_mascota`, `mostrar_informacion`, `main`) y variables, sin uso de clases ni objetos.
2. **Programación Orientada a Objetos (`programacion_poo/`):**
   - `mascota.py`: Define la clase `Mascota` con los atributos `nombre`, `especie` y `edad`, y los métodos `mostrar_informacion()` y `hacer_sonido()`.
   - `main.py`: Importa la clase `Mascota`, crea dos objetos distintos (`Max` y `Luna`) y ejecuta sus métodos.

---

## Estructura del repositorio
```text
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── mascota.py
│   └── main.py
└── README.md
