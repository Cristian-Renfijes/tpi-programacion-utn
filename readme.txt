# Gestión de Datos de Países en Python

**Universidad Tecnológica Nacional (UTN)**
**Carrera:** Tecnicatura Universitaria en Programación
**Materia:** Programación 1
**Comisión:** 10
**Año/Cuatrimestre:** 1 Año P1 2026

---

## Equipo de Trabajo (Integrantes)
* **Integrante 1:** Cristian Emanuel Renfijes - Legajo: 19220
* **Integrante 2:** Joaquin Bianco Merlini - Legajo: 17437

**Docentes a cargo:**
* Profesora: Cinthia Rigoni
* Auxiliar: Tomás Ferro

---

## Enlaces Importantes
* **Video Demostrativo:** https://youtu.be/Sc_sQWUQePY

---

## Descripción del Proyecto
Este proyecto es una aplicación de consola desarrollada en Python 3.x que permite gestionar información demográfica y geográfica de diversos países del mundo. El sistema implementa la lectura y persistencia de datos mediante un archivo CSV e integra funcionalidades completas de filtrado, búsqueda, actualización, ordenamiento y generación de estadísticas descriptivas.

El objetivo principal es aplicar los conceptos fundamentales de programación estructurada, modularización, manejo de estructuras de datos (listas y diccionarios) y control de flujo.

---

## Instrucciones de Ejecución

### Prerrequisitos
* Tener instalado **Python 3.x** en el sistema.
* No requiere la instalación de librerías de terceros (se utiliza la librería estándar `csv` nativa de Python).

### Pasos para ejecutar

1. Extraer el archivo `.zip` de la entrega.
2. Entrar a la carpeta extraída (por ejemplo, "Programa").
3. Abrir la terminal en esa ubicación. En Windows, puedes escribir `cmd` directamente en la barra de direcciones de la carpeta y presionar Enter. 
   * En caso contrario, abrir la terminal y utilizar el comando:
     ```bash
     cd "ruta\de\la\carpeta"
     ```
4. Asegurarse de que los archivos `paises.csv` y `main.py` se encuentren exactamente en la misma ruta.
5. Ejecutar el script principal ingresando el siguiente comando:
   ```bash
   python main.py
```

Estructura del Sistema (Menú Principal)
La aplicación cuenta con un menú interactivo que ofrece las siguientes operaciones:

Agregar un país: Permite ingresar un nuevo registro validando que los datos no estén vacíos y que la población/superficie sean numéricos.

Actualizar datos de un país: Búsqueda por nombre exacto para modificar métricas de población y superficie.

Buscar un país por nombre: Filtro de coincidencias exactas o parciales.

Filtrar países: Opciones para acotar la lista por continente o rangos numéricos de población/superficie.

Ordenar países: Algoritmos de ordenamiento ascendente o descendente según el criterio elegido (Alfabético, Población o Superficie).

Mostrar estadísticas: Cálculo de extremos (mayor/menor población), promedios globales y conteo de países por continente.

Ejemplos de Entrada y Salida
Ejemplo 1: Búsqueda Exitosa

Plaintext
Ingrese el nombre o parte del nombre a buscar: argen

Se encontraron 1 coincidencia(s):
- Argentina | Continente: América | Población: 45376763 | Superficie: 2780400 km2
Ejemplo 2: Validación de Errores (Ingreso Inválido)

Plaintext
Ingrese la población (número entero): mil
Error: Debe ingresar un número entero válido.
Ingrese la población (número entero): 100000