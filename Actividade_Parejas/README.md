# POO II — Unidad 2: Interfaces Gráficas con Qt Designer y MVC

**Institución:** Instituto Superior Universitario Tecnológico del Azuay (TEC Azuay)  
**Carrera:** Tecnología Superior en Desarrollo de Software — M3A (Período 2026-2P)  
**Docente:** Ing. Verónica Chimbo Coronel  

## Datos del Estudiante y del Caso
* **Estudiante:** Rene Dominguez
* **Modalidad:** Individual
* **Caso asignado:** Caso 15 — Floristería Las Flores

---

## Estructura de la Carpeta de Entrega (`Actividade_Parejas/`)

```text
Actividade_Parejas/
├── README.md
├── registro_mvc/                  # Parte 2: Ejemplo guiado (Registro de Estudiantes)
│   ├── main.py
│   ├── modelo.py
│   ├── vista.py
│   ├── controlador.py
│   ├── ventana_registro.ui
│   ├── estilo.qss
│   └── logo.png
├── caso_Nro_15_floristeria/       # Parte 3: Caso asignado (Floristería Las Flores)
│   ├── main.py
│   ├── Modelo/
│   ├── Vista/
│   └── Controlador/
└── capturas/                      # Evidencias de ejecución y pruebas

Cómo Ejecutar el Programa

    Instalar dependencias: pip install PyQt6
Ejecutar el ejemplo guiado (Parte 2 — Registro de Estudiantes):

    cd Actividade_Parejas/registro_mvc
    python main.py
Ejecutar el Caso 15 (Parte 3 — Floristería Las Flores):
    cd Actividade_Parejas/caso_Nro_15_floristeria
    python main.py

## Qué hizo cada integrante

**Modalidad de trabajo:** Individual (proyecto desarrollado íntegramente por una sola estudiante).

| Estudiante | Actividades y aportes realizados |
| :--- | :--- |
| **[Rene Dominguez]** | • **Configuración del repositorio:** Creación de la estructura de carpetas (`registro_mvc` y `caso_Nro_15_floristeria`), archivo `.gitignore` y gestión de commits.<br>• **Ejemplo guiado (`registro_mvc`):** Diseño de `ventana_registro.ui` en Qt Designer, programación del modelo con validaciones y CSV (`modelo.py`), vista con resaltado de errores QSS (`vista.py`), controlador (`controlador.py`) y ejecución de las 5 pruebas.<br>• **Caso 15 — Floristería (`caso_Nro_15_floristeria`):** Diseño de `ventana_floristeria.ui`, separación de clases en carpetas (`Modelo/`, `Vista/`, `Controlador/`), lógica de inventario, pedidos con domicilio, anulaciones con devolución de stock, reporte general y persistencia en `.txt`.<br>• **Documentación y evidencias:** Toma de capturas de pantalla de todas las pruebas y redacción completa del `README.md`. |