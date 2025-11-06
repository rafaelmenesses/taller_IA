import google.generativeai as genai
import sys

# --- CONFIGURACIÓN ---
# Vuelve a pegar tu clave API aquí
API_KEY = "AIzaSyAyaPz3tqXHHdbNoGnS6X3lklXhBjwkDJY" 

if API_KEY == "AQUÍ_VA_TU_CLAVE_API_PERSONAL_Y_SECRETA":
    print("Error: Reemplaza el texto de ejemplo con tu clave API real.")
    sys.exit()

try:
    genai.configure(api_key=API_KEY)
except Exception as e:
    print(f"Error configurando la API: {e}")
    sys.exit()

# --- BÚSQUEDA DE MODELOS ---
print("Buscando modelos disponibles para tu clave API...")
print("Estos son los modelos que puedes usar:\n")

try:
    # 1. Obtenemos la lista de todos los modelos
    for m in genai.list_models():
        # 2. Filtramos solo los que pueden "generar contenido"
        if 'generateContent' in m.supported_generation_methods:
            # 3. Imprimimos su nombre oficial
            print(f"  * {m.name}")

    print("\n--- Instrucciones ---")
    print("1. Elige uno de los nombres de la lista de arriba (ej. 'models/gemini-1.5-flash-latest').")
    print("2. Copia ese nombre EXACTAMENTE como aparece.")
    print("3. Pégalo en tu código original, en la línea 'model = genai.GenerativeModel(...)'")

except Exception as e:
    print(f"Ocurrió un error al intentar listar los modelos: {e}")
    print("Verifica que tu clave API sea correcta y tenga permisos.")