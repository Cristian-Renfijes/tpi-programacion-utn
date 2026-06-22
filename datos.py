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
        print(f" Error inesperado: {e}")
        
    return lista_paises

if __name__ == "__main__":
    mis_paises = cargar_paises('paises.csv')
    print(mis_paises)