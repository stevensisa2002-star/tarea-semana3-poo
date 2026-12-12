Tarea Semana 3 — Programación Tradicional vs. Programación Orientada a Objetos

 Estudiante
- **Nombre completo:** Quilligana Sisa Ronal Steven 
- **Asignatura:** Programación Orientada a Objetos
- **Tema:** Comparación de dos formas de resolver el mismo problema: registrar y mostrar los datos de una mascota (nombre, especie y edad).

 Descripción de los programas

1. **programacion_tradicional/tradicional.py**
   - Programación Tradicional: funciones y variables, sin clases ni objetos.
   - `registrar_mascota()` pide nombre, especie y edad por teclado.
   - `mostrar_mascota()` muestra los datos de forma organizada.
   - Registra dos mascotas: Lola (Vaca) y Juana (Gallina).

2. **programacion_poo/**
   - `mascota.py`: clase `Mascota` con atributos `nombre`, `especie`, `edad` y métodos `mostrar_informacion()` y `hacer_sonido()`.
   - `main.py`: crea dos objetos (`mascota1` y `mascota2`) y ejecuta sus métodos.

 Estructura del repositorio

```
.
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md
```

 Cómo ejecutar

```bash
cd programacion_tradicional
python tradicional.py

cd ../programacion_poo
python main.py
```

 Reflexión: diferencias entre Tradicional y POO

| Aspecto | Programación Tradicional | Programación Orientada a Objetos |
|---|---|---|
| Organización | Funciones y variables sueltas | Clases que agrupan atributos y métodos |
| Datos y lógica | Separados; los datos se pasan a las funciones | Juntos dentro del objeto |
| Reutilización | Se repite lógica con varios registros | Se crean varios objetos de una misma clase |
| Modelado | Procedimientos paso a paso | Entidades reales con estado y acciones |
| Mantenimiento | Más difícil al crecer el programa | Más ordenado y fácil de extender |

**Conclusión:** La Programación Tradicional resuelve problemas pequeños con funciones, mientras que la POO organiza el código en objetos que combinan datos y comportamientos, facilitando la reutilización y el mantenimiento cuando el sistema crece.
