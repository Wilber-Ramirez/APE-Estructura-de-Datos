# Agenda telefónica — Guía de Prácticas #01

## Requisitos

- Python 3.10 o superior.
- No se requieren librerías externas.

## Ejecución

En una terminal ubicada en esta carpeta, ejecutar:

```bash
python agenda_telefonica.py
```

En algunos equipos el comando puede ser `python3 agenda_telefonica.py`.

## Opciones del programa

1. **Registrar contacto:** solicita nombre, teléfono, correo, categoría, edad y condición de favorito.
2. **Visualizar contactos:** muestra el vector completo de registros.
3. **Consultar por criterio:** busca por nombre, teléfono, correo o categoría.
4. **Mostrar reporte de resumen:** presenta la matriz por categoría y condición de favorito.
5. **Salir:** termina la aplicación.

La aplicación inicia con cuatro registros de prueba para que el funcionamiento se pueda demostrar de inmediato. Estos datos son de ejemplo y pueden eliminarse del método `cargar_datos_demo` si se desea comenzar con una agenda vacía.

## Prueba recomendada para las capturas

1. Ejecute el programa y capture el menú inicial.
2. Seleccione `2` y capture la visualización de los cuatro contactos.
3. Seleccione `3`, escriba `familia` y capture la consulta filtrada.
4. Seleccione `4` y capture la matriz y el reporte.
5. Seleccione `1` y registre un contacto nuevo.
6. Para evidenciar validación, escriba primero una edad no válida, como `abc`, y luego una edad correcta. Repita con una opción de menú `9`.
7. Seleccione `5` y capture la salida de finalización.

## GitHub

Crear un repositorio público llamado, por ejemplo, `guia1-estructura-datos-agenda` y subir:

```bash
git init
git add agenda_telefonica.py README.md informe_practica.md
 git commit -m "Desarrollar agenda telefónica para guía 1"
git branch -M main
git remote add origin https://github.com/TU-USUARIO/guia1-estructura-datos-agenda.git
git push -u origin main
```

Reemplazar `TU-USUARIO` por el nombre real de la cuenta de GitHub. El enlace final del repositorio debe quedar público y debe colocarse en el informe.
