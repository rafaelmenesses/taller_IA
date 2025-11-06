import pandas as pd
import json

def convertir_json_a_excel(json_data, archivo_excel_salida):
    """
    Convierte datos JSON a una tabla de Excel.
    """
    
    print(f"Cargando {len(json_data)} registros...")
    
    # Cargar los datos JSON en un DataFrame de Pandas
    df = pd.DataFrame(json_data)
    
    # .explode('compras') toma la lista de 'compras' y crea una fila nueva para cada
    # elemento de la lista.
    # Los usuarios con 'compras' vacías (como Laura) se conservarán,
    # pero tendrán 'NaN' (Vacío) en las columnas de compra.
    df_exploded = df.explode('compras')

    # Ahora 'compras' es una columna de diccionarios (o NaN).
    # Usamos .apply(pd.Series) para convertir esos diccionarios en columnas.
    compras_normalizadas = df_exploded['compras'].apply(pd.Series)
    
    # Renombrar las nuevas columnas para evitar confusiones
    compras_normalizadas = compras_normalizadas.rename(columns={
        'producto_id': 'compra.producto_id',
        'cantidad': 'compra.cantidad'
    })

    # Unir todo, eliminando la columna original 'compras' (que ahora es inútil)
    df_final = df_exploded.drop('compras', axis=1)
    
    # Unimos el DataFrame principal con las nuevas columnas de compras
    # reset_index(drop=True) limpia el índice duplicado creado por .explode()
    df_final = df_final.join(compras_normalizadas).reset_index(drop=True)

    # Reordenar columnas para que se vea más lógico
    columnas_meta = ['id', 'nombre', 'email', 'activo']
    columnas_compras = ['compra.producto_id', 'compra.cantidad']
    df_final = df_final[columnas_meta + columnas_compras]

    # Imprimir la tabla resultante en la consola
    print("\n--- Vista Previa de la Tabla Tabulada ---")
    print(df_final.to_string()) # .to_string() muestra todas las filas

    # Guardar en un archivo Excel
    df_final.to_excel(archivo_excel_salida, index=False)
    print(f"\n¡Éxito! Datos guardados en '{archivo_excel_salida}'")


# --- EJECUCIÓN DEL CÓDIGO ---
if __name__ == "__main__":
    
    # Nombre de tu archivo JSON
    nombre_archivo_json = "mis_datos.json"
    
    # Nombre del archivo que se creará
    nombre_archivo_salida = "reporte_compras.xlsx"
    
    # --- Cargar datos desde el archivo ---
    try:
        with open(nombre_archivo_json, 'r', encoding='utf-8') as f:
            datos_desde_archivo = json.load(f)
        
        # Ejecutar la misma función con los datos del archivo
        convertir_json_a_excel(datos_desde_archivo, nombre_archivo_salida)
        
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo '{nombre_archivo_json}'")
    except json.JSONDecodeError:
        print(f"Error: El archivo '{nombre_archivo_json}' no es un JSON válido.")