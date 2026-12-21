# UNIVERSIDAD ESTATAL AMAZÓNICA
## Guía de Prácticas #01: Identificación y aplicación de tipos de datos en la resolución de problemas

**Asignatura:** Estructura de datos  
**Unidad:** Tipos de datos  
**Estudiante:** [ESCRIBIR NOMBRE COMPLETO]  
**Carrera:** Tecnologías de la Información  
**Período:** octubre 2026 – abril 2027  
**Fecha:** [ESCRIBIR FECHA DE ENTREGA]

> Antes de entregar, reemplazar los campos entre corchetes, agregar las capturas reales y colocar el enlace público de GitHub y el enlace del video de defensa.

## 1. Introducción

La estructura de datos permite organizar información para almacenarla, consultarla y procesarla de forma ordenada. En esta práctica se desarrolló una agenda telefónica para registrar y consultar contactos de un contexto cotidiano. Cada contacto contiene nombre, número telefónico, correo electrónico, categoría, edad y condición de favorito.

La solución fue implementada en Python. Se empleó una clase `Contacto` para representar cada registro y una clase `AgendaTelefonica` para administrar el conjunto de contactos. La agenda utiliza un vector de registros y una matriz de resumen. También incorpora validaciones de entrada y control de errores para evitar datos incompletos o inconsistentes.

## 2. Objetivos

### Objetivo general

Desarrollar una aplicación de agenda telefónica que permita registrar y consultar información de contactos mediante tipos de datos primitivos, registros, vectores, matrices y programación orientada a objetos.

### Objetivos específicos

- Identificar los datos que intervienen en una agenda telefónica y asignarles tipos adecuados.
- Organizar cada contacto mediante una clase con atributos encapsulados.
- Almacenar los registros en un vector y generar una matriz de resumen por categoría y condición de favorito.
- Validar entradas y controlar errores durante la ejecución.
- Comprobar el funcionamiento mediante pruebas y explicar las decisiones de diseño.

## 3. Desarrollo

### 3.1 Problema seleccionado

Se seleccionó el problema **Agenda telefónica**. Una agenda necesita guardar datos de diferentes naturalezas. El sistema debe registrar contactos, visualizar la información completa, consultar por un criterio y mostrar un resumen por categoría y condición de favorito.

### 3.2 Datos y tipos utilizados

| Dato | Tipo | Justificación |
|---|---|---|
| `nombre` | `str` | Guarda nombres y apellidos como texto. |
| `telefono` | `str` | Se almacena como texto porque puede contener ceros iniciales y no se realizan operaciones aritméticas. |
| `correo` | `str` | Representa una dirección electrónica. |
| `categoria` | `str` | Permite clasificar el contacto como `familia`, `trabajo` u `otro`. |
| `edad` | `int` | Representa una cantidad entera de años. |
| `favorito` | `bool` | Solo admite dos estados: favorito o no favorito. |
| `contactos` | `list[Contacto]` | Es el vector que almacena los registros de la agenda. |
| `matriz` | `list[list[int]]` | Resume cantidades por categoría y condición de favorito. |

### 3.3 Clases y encapsulamiento

La clase `Contacto` representa un registro individual. Sus atributos se escribieron con doble guion bajo indirecto mediante nombres internos que comienzan con guion bajo. El acceso se realiza mediante propiedades de solo lectura. El método `cambiar_favorito` controla la modificación del estado favorito.

La clase `AgendaTelefonica` administra el vector privado `__contactos`. Sus operaciones principales son `registrar`, `buscar`, `matriz_resumen` y `resumen_texto`. La propiedad `contactos` devuelve una copia del vector para evitar que el código externo modifique directamente la colección interna.

### 3.4 Validación y control de errores

El programa valida que el nombre no quede vacío. El teléfono debe tener entre siete y quince dígitos. El correo debe contener una arroba, un punto posterior y ningún espacio. La categoría se limita a tres valores permitidos. La edad debe ser un entero entre uno y ciento veinte.

Las conversiones de texto a entero se realizan dentro de un bloque `try/except`. Así, si el usuario escribe letras en el campo de edad, el programa muestra un mensaje y vuelve a solicitar el dato. También se controla el registro de teléfonos duplicados y la selección de opciones inexistentes en el menú.

### 3.5 Menú de la aplicación

El menú contiene las opciones exigidas por la guía:

1. Registrar contacto.
2. Visualizar contactos.
3. Consultar por criterio.
4. Mostrar reporte de resumen.
5. Salir.

La consulta acepta una palabra o parte de ella y la compara con nombre, teléfono, correo y categoría. El reporte organiza las cantidades en una matriz cuyas filas representan categorías y cuyas columnas representan contactos no favoritos, favoritos y total.

## 4. Resultados

La prueba automatizada confirmó que el programa compila y ejecuta las funciones principales. Con los cuatro registros iniciales, el reporte generado fue:

```text
Categoría        No fav.  Favoritos  Total
----------------------------------------------
familia               1          1      2
trabajo               1          0      1
otro                  0          1      1
----------------------------------------------
TOTAL                 2          2      4
```

La consulta por la palabra `familia` devuelve a Ana Torres y Lucía Paredes. El registro de un nuevo contacto también fue probado correctamente. La opción `9` produjo el mensaje de opción no válida, por lo que se comprobó el control de errores del menú.

### 4.1 Evidencias que deben insertarse

Insertar en esta sección las capturas tomadas durante la ejecución. Cada imagen debe mostrar la ventana del programa y, cuando sea posible, el nombre del archivo o la terminal.

- **Figura 1.** Menú principal de la agenda.
- **Figura 2.** Visualización del vector de contactos.
- **Figura 3.** Consulta por la categoría `familia`.
- **Figura 4.** Matriz y reporte de resumen.
- **Figura 5.** Registro exitoso de un nuevo contacto.
- **Figura 6.** Validación de una edad incorrecta y recuperación del programa.
- **Figura 7.** Control de una opción de menú no válida.
- **Figura 8.** Programa finalizado correctamente.

Bajo cada captura colocar una breve explicación de una oración. Por ejemplo: “La Figura 4 muestra la matriz de resumen, organizada por categoría y condición de favorito”.

## 5. Análisis de las estructuras utilizadas

### Vector de registros

El vector `list[Contacto]` permite almacenar una cantidad variable de contactos. Su ventaja es el acceso secuencial sencillo y la facilidad para agregar nuevos registros. También permite recorrer todos los contactos para visualizarlos o filtrarlos. Su desventaja es que una búsqueda por criterio revisa los elementos uno por uno, por lo que puede ser lenta si la agenda crece mucho.

### Matriz de resumen

La matriz de dos dimensiones organiza los resultados por filas y columnas. En esta solución, cada fila corresponde a una categoría y cada columna representa no favoritos, favoritos y total. Su ventaja es que facilita la lectura de los acumulados. Su desventaja es que las filas y columnas tienen una estructura fija, por lo que una nueva categoría requiere actualizar la lista de categorías y el cálculo del resumen.

### Registros mediante clases

La clase `Contacto` agrupa datos relacionados en un solo objeto. Esto evita manejar variables separadas para cada contacto. La clase `AgendaTelefonica` concentra las operaciones sobre la colección. El encapsulamiento protege el vector interno y mejora el mantenimiento. Como desventaja, la solución requiere más código que una lista simple de diccionarios, aunque ofrece una organización más clara para un proyecto orientado a objetos.

## 6. Uso de inteligencia artificial

Para esta práctica se utilizó un agente de inteligencia artificial como apoyo para interpretar la guía, proponer la estructura inicial del programa, revisar validaciones y organizar el informe. El agente utilizado fue **Manus**. Las instrucciones principales fueron: analizar los requisitos de la guía, desarrollar una agenda telefónica en Python con clases, encapsulamiento, vectores, matrices, validaciones y menú, y revisar su funcionamiento.

La solución fue revisada mediante compilación y ejecución de pruebas. El estudiante debe comprender el código, modificar los datos de ejemplo si es necesario y explicar cada estructura durante la defensa en video. El uso de inteligencia artificial no reemplaza la revisión ni la responsabilidad del estudiante sobre el resultado final.

## 7. Conclusiones

La aplicación desarrollada cumple con el registro, visualización, consulta y reporte de contactos. El problema permitió aplicar datos enteros, texto y lógicos dentro de una estructura orientada a objetos.

El vector de registros fue adecuado para almacenar los contactos. La matriz permitió presentar un resumen compacto por categoría y condición de favorito. Las validaciones evitaron edades fuera de rango, teléfonos incorrectos, correos incompletos, categorías no permitidas y opciones inexistentes.

La práctica evidenció que la selección de una estructura depende del tipo de operación que se necesita realizar. Las clases organizaron el código y separaron los datos de las operaciones de la agenda. El programa fue probado con registros iniciales, consultas, registro de nuevos datos y entradas inválidas.

## 8. Bibliografía

Python Software Foundation. (2026). *Data structures*. Python Documentation. https://docs.python.org/3/tutorial/datastructures.html

Python Software Foundation. (2026). *Classes*. Python Documentation. https://docs.python.org/3/tutorial/classes.html

Python Software Foundation. (2026). *Errors and exceptions*. Python Documentation. https://docs.python.org/3/tutorial/errors.html

Python Software Foundation. (2026). *Dataclasses — Data Classes*. Python Documentation. https://docs.python.org/3/library/dataclasses.html

> Si la universidad solicita la fecha exacta de consulta, agregar al final de cada referencia: “Recuperado el 19 de diciembre de 2026”.

## 9. Anexos

### Anexo A. Código fuente

**Repositorio público de GitHub:** [PEGAR AQUÍ EL ENLACE DEL REPOSITORIO]

**Archivo principal:** `agenda_telefonica.py`

**Instrucción de ejecución:**

```bash
python3 agenda_telefonica.py
```

### Anexo B. Video de defensa

**Enlace accesible al video:** [PEGAR AQUÍ EL ENLACE DEL VIDEO]

El video debe mostrar el rostro del estudiante durante la explicación. Debe incluir la presentación, el problema seleccionado, la ejecución de cada opción, una entrada no válida, las estructuras de datos, sus ventajas y desventajas, el uso de inteligencia artificial y las conclusiones.

### Anexo C. Guion breve para el video

1. “Mi nombre es [nombre] y presentaré la Guía de Prácticas número 1 de Estructura de Datos”.
2. “Seleccioné una agenda telefónica para registrar y consultar contactos”.
3. “La clase `Contacto` representa cada registro. La clase `AgendaTelefonica` administra el vector de contactos”.
4. “Los campos de texto son cadenas, la edad es un entero y favorito es un dato lógico”.
5. “Ahora mostraré el menú, la visualización, la consulta y el reporte de matriz”.
6. “También probaré una entrada incorrecta para demostrar la validación”.
7. “El vector facilita almacenar registros. La matriz resume cantidades por categoría. Las clases organizan los datos y las operaciones”.
8. “Concluyo que la solución cumple el registro, la consulta, la validación y el reporte solicitados”.
