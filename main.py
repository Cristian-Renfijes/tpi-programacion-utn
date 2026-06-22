import csv

def cargar_paises(ruta_archivo):
    """
    Lee el archivo CSV de países, convierte los tipos numéricos 
    y retorna una lista de diccionarios.
    """
    lista_paises = []
    try:
        with open(ruta_archivo, mode='r', encoding='utf-8') as archivo:
            lector = csv.reader(archivo)
            next(lector) 
            
            for fila in lector:
                if len(fila) == 4:
                    pais = {
                        "nombre": fila[0].strip(),
                        "poblacion": int(fila[1].strip()),
                        "superficie": int(fila[2].strip()),
                        "continente": fila[3].strip()
                    }
                    lista_paises.append(pais)
        print(" Base de datos de países cargada correctamente.")
    except FileNotFoundError:
        print(f" Error crítico: No se encontró el archivo '{ruta_archivo}'.")
    except ValueError:
        print(" Error de formato: La población y superficie deben ser números enteros válidos.")
    except Exception as e:
        print(f" Error inesperado al cargar el archivo: {e}")
        
    return lista_paises

def pedir_entero(mensaje):
    """Valida que el usuario ingrese un número entero positivo."""
    while True:
        valor = input(mensaje).strip()
        if valor.isdigit():
            return int(valor)
        print(" Error: Debe ingresar un número entero válido.")

def agregar_pais(lista_paises):
    """Agrega un nuevo país validando que no haya campos vacíos."""
    nombre = input("Ingrese el nombre del país: ").strip()
    continente = input("Ingrese el continente: ").strip()
    
    if not nombre or not continente:
        print(" Error: El nombre y el continente no pueden estar vacíos.")
        return

    poblacion = pedir_entero("Ingrese la población (número entero): ")
    superficie = pedir_entero("Ingrese la superficie en km2 (número entero): ")

    nuevo_pais = {
        "nombre": nombre,
        "poblacion": poblacion,
        "superficie": superficie,
        "continente": continente
    }
    lista_paises.append(nuevo_pais)
    print(f" País '{nombre}' agregado exitosamente.")

def actualizar_pais(lista_paises):
    """Busca un país por nombre exacto y actualiza sus datos numéricos."""
    nombre_buscado = input("Ingrese el nombre exacto del país a actualizar: ").strip().lower()
    
    for pais in lista_paises:
        if pais["nombre"].lower() == nombre_buscado:
            print(f" País encontrado: {pais['nombre']}. Ingrese los nuevos datos.")
            pais["poblacion"] = pedir_entero("Nueva población: ")
            pais["superficie"] = pedir_entero("Nueva superficie en km2: ")
            print(" Datos actualizados correctamente.")
            return
            
    print(" País no encontrado.")

def buscar_pais(lista_paises):
    """Busca países por coincidencia parcial o exacta de nombre."""
    termino = input("Ingrese el nombre o parte del nombre a buscar: ").strip().lower()
    resultados = [p for p in lista_paises if termino in p["nombre"].lower()]
    
    if resultados:
        print(f"\n Se encontraron {len(resultados)} coincidencia(s):")
        for p in resultados:
            print(f"- {p['nombre']} | Continente: {p['continente']} | Población: {p['poblacion']} | Superficie: {p['superficie']} km2")
    else:
        print(" No se encontraron países con ese término.")

def filtrar_paises(lista_paises):
    """Filtra la lista según continente o rangos numéricos."""
    print("\n--- Opciones de Filtro ---")
    print("1. Por Continente")
    print("2. Por Rango de Población")
    print("3. Por Rango de Superficie")
    
    opcion = input("Elija un filtro (1-3): ").strip()
    resultados = []

    if opcion == '1':
        cont_buscado = input("Ingrese el continente: ").strip().lower()
        resultados = [p for p in lista_paises if p["continente"].lower() == cont_buscado]
    elif opcion == '2':
        min_pob = pedir_entero("Población mínima: ")
        max_pob = pedir_entero("Población máxima: ")
        resultados = [p for p in lista_paises if min_pob <= p["poblacion"] <= max_pob]
    elif opcion == '3':
        min_sup = pedir_entero("Superficie mínima: ")
        max_sup = pedir_entero("Superficie máxima: ")
        resultados = [p for p in lista_paises if min_sup <= p["superficie"] <= max_sup]
    else:
        print(" Opción inválida.")
        return

    if resultados:
        print(f"\n Resultados del filtro ({len(resultados)} países):")
        for p in resultados:
            print(f"- {p['nombre']} | {p['continente']} | Pob: {p['poblacion']} | Sup: {p['superficie']} km2")
    else:
        print(" Ningún país cumple con el filtro ingresado.")

def ordenar_paises(lista_paises):
    """Ordena la lista original según el criterio elegido."""
    if not lista_paises:
        print(" No hay datos para ordenar.")
        return

    print("\n--- Opciones de Ordenamiento ---")
    print("1. Por Nombre (Alfabético)")
    print("2. Por Población")
    print("3. Por Superficie")
    
    opcion = input("Elija un criterio (1-3): ").strip()
    
    if opcion not in ['1', '2', '3']:
        print(" Opción inválida.")
        return
        
    orden = input("¿Orden ascendente? (s/n): ").strip().lower()
    es_descendente = (orden == 'n')

    if opcion == '1':
        lista_paises.sort(key=lambda p: p["nombre"], reverse=es_descendente)
    elif opcion == '2':
        lista_paises.sort(key=lambda p: p["poblacion"], reverse=es_descendente)
    elif opcion == '3':
        lista_paises.sort(key=lambda p: p["superficie"], reverse=es_descendente)

    print(" Lista ordenada exitosamente.")

def mostrar_estadisticas(lista_paises):
    """Calcula y muestra indicadores estadísticos del dataset."""
    if not lista_paises:
        print(" No hay datos para calcular estadísticas.")
        return

    pais_mayor_pob = max(lista_paises, key=lambda p: p["poblacion"])
    pais_menor_pob = min(lista_paises, key=lambda p: p["poblacion"])
    
    total_pob = sum(p["poblacion"] for p in lista_paises)
    total_sup = sum(p["superficie"] for p in lista_paises)
    promedio_pob = total_pob / len(lista_paises)
    promedio_sup = total_sup / len(lista_paises)
    
    conteo_continentes = {}
    for p in lista_paises:
        cont = p["continente"]
        conteo_continentes[cont] = conteo_continentes.get(cont, 0) + 1

    print("\n --- ESTADÍSTICAS GLOBALES --- ")
    print(f" País con MAYOR población: {pais_mayor_pob['nombre']} ({pais_mayor_pob['poblacion']} hab.)")
    print(f" País con MENOR población: {pais_menor_pob['nombre']} ({pais_menor_pob['poblacion']} hab.)")
    print(f" Promedio de población: {promedio_pob:,.2f} habitantes")
    print(f" Promedio de superficie: {promedio_sup:,.2f} km2")
    
    print("\n Cantidad de países por continente:")
    for cont, cantidad in conteo_continentes.items():
        print(f"   - {cont}: {cantidad} país(es)")

def mostrar_menu():
    print("\n" + "="*40)
    print(" GESTIÓN DE DATOS DE PAÍSES ")
    print("="*40)
    print("1. Agregar un país")
    print("2. Actualizar datos de un país")
    print("3. Buscar un país por nombre")
    print("4. Filtrar países")
    print("5. Ordenar países")
    print("6. Mostrar estadísticas")
    print("7. Salir")
    print("="*40)

def main():
    ruta_csv = 'paises.csv'
    lista_paises = cargar_paises(ruta_csv)
    
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-7): ").strip()
        
        if opcion == '1':
            print("\n--- Módulo: Agregar País ---")
            agregar_pais(lista_paises)
        elif opcion == '2':
            print("\n--- Módulo: Actualizar País ---")
            actualizar_pais(lista_paises)
        elif opcion == '3':
            print("\n--- Módulo: Buscar País ---")
            buscar_pais(lista_paises)
        elif opcion == '4':
            print("\n--- Módulo: Filtrar Países ---")
            filtrar_paises(lista_paises)
        elif opcion == '5':
            print("\n--- Módulo: Ordenar Países ---")
            ordenar_paises(lista_paises)
            if lista_paises:
                print("\n Estado actual de la lista organizada:")
                for p in lista_paises:
                    print(f"- {p['nombre']} | {p['continente']} | Pob: {p['poblacion']} | Sup: {p['superficie']} km2")
        elif opcion == '6':
            print("\n--- Módulo: Estadísticas ---")
            mostrar_estadisticas(lista_paises)
        elif opcion == '7':
            print("\nSaliendo del sistema... ¡Hasta luego!")
            break
        else:
            print("\n Opción no válida. Por favor, ingrese un número del 1 al 7.")

if __name__ == "__main__":
    main()