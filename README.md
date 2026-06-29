# Sistema de Gestión de Restaurante - POO Modular en Python

**Estudiante:** [ROBINSON ENRIQUE SHARIAN PINCHU]  
**Asignatura:** Programación Orientada a Objetos  
**Ciclo Académico:** Tarea Semana 5  

---

## 1. Descripción del Sistema
Este proyecto consiste en un sistema básico de gestión interna para un restaurante desarrollado bajo el paradigma de **Programación Orientada a Objetos (POO)** en Python. El sistema no incluye interfaces complejas ni menús interactivos innecesarios; en su lugar, se enfoca estrictamente en demostrar una arquitectura de software limpia, modular y robusta. 

Permite la instanciación, tipado y almacenamiento estructurado de dos entidades esenciales en el contexto gastronómico: **Productos** (comidas, bebidas) y **Clientes**, centralizando su control mediante un módulo de servicios que administra la persistencia temporal en colecciones de datos dinámicas.

---

## 2. Explicación de la Estructura del Proyecto
El diseño del software sigue de forma rigurosa la estructura de carpetas y modularización solicitada:

*   `restaurante_app/`: Raíz contenedora del proyecto.
    *   `modelos/`: Paquete que almacena las clases que moldean los datos del mundo real.
        *   `producto.py`: Define atributos físicos y comerciales de los platillos.
        *   `cliente.py`: Define los datos de identificación y localización de los usuarios del local.
    *   `servicios/`: Paquete que gestiona las reglas de negocio.
        *   `restaurante.py`: Entidad lógica principal que asume la responsabilidad de encapsular y operar las listas de datos compuestos.
    *   `main.py`: El script de entrada exclusivo del software. Orquesta la creación de datos de prueba y la llamada a los reportes por consola.

---

## 3. Tipos de Datos y Convenciones Utilizados

### Tipos de Datos Básicos y Compuestos
Para garantizar la integridad semántica del código, se implementaron anotaciones de tipo explícitas:
*   `str`: Para cadenas de texto descriptivas (ej. nombres, identificaciones).
*   `int`: Para variables de conteo discreto (ej. stock, números de mesa).
*   `float`: Para campos que requieren precisión decimal (ej. precios unitarios).
*   `bool`: Para validaciones lógicas binarias (ej. saber si un producto es vegetariano o si un cliente posee reserva).
*   `list[]`: Utilizado como el **tipo de dato compuesto** requerido para agrupar de forma dinámica los objetos generados.

### Convenciones de Nombres
Cumpliendo con los estándares de la comunidad de Python (PEP 8) y las pautas impuestas en la actividad:
*   **PascalCase**: Asignado sin excepciones a los nombres de las clases (`Producto`, `Cliente`, `Restaurante`).
*   **snake_case**: Empleado metódicamente en funciones, nombres de métodos, variables locales y atributos propios de los objetos (ej. `registrar_producto`, `es_veggie`).

---

## 4. Reflexión sobre las Buenas Prácticas en Proyectos Modulares

La programación modular y el uso riguroso de identificadores descriptivos representan pilares fundamentales en la ingeniería de software moderna por las siguientes razones:

1.  **Mantenibilidad y Escalabilidad:** Al segmentar las responsabilidades en archivos bien definidos (`modelos` aislados de los `servicios`), cualquier cambio futuro en las propiedades de un cliente o en la lógica de cobro del restaurante impactará únicamente a su archivo correspondiente, evitando romper el comportamiento del sistema global.
2.  **Comprensión y Trabajo en Equipo:** Evitar nombres genéricos o ambiguos como `x`, `dato` u `objeto` transforma el código en documentación autoexplicativa. Cualquier desarrollador ajeno al desarrollo inicial puede deducir la naturaleza del negocio y la arquitectura del código de forma inmediata.
3.  **Prevención de Errores en Tiempo de Desarrollo:** Forzar el tipado estricto mediante anotaciones (`nombre: str`) minimiza de forma drástica fallos lógicos habituales en lenguajes de tipado dinámico, como intentar concatenar textos con operaciones matemáticas de coma flotante.