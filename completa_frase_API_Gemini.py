import google.generativeai as genai
import os

# --- 1. Configuración ---
try:
    API_KEY = "AIzaSyA9Xfsik2IcTkx8FDeiHVbQP1BSxNxTT_k" 
    
    if API_KEY != "AIzaSyA9Xfsik2IcTkx8FDeiHVbQP1BSxNxTT_k":
        print("Error: No has reemplazado la línea de ejemplo.")
        print("Debes ir a Google AI Studio, generar tu clave API y pegarla en el código.")
        exit()
        
    genai.configure(api_key=API_KEY)

except Exception as e:
    print(f"Error configurando la API: {e}")
    print("Asegúrate de haber instalado 'google-generativeai'")
    exit()


def iniciar_autocompletador_avanzado():
    """
    Usa un LLM verdadero (Gemini Flash) para completar frases
    de forma inteligente.
    """
    
    # Cargar el modelo
    print("Conectando con el Modelo de Lenguaje Grande (Gemini)...")
    try:
        model = genai.GenerativeModel('models/gemini-2.5-flash-preview-05-20')
    except Exception as e:
        print(f"Error al cargar el modelo: {e}")
        return

    print("¡Modelo listo! Escribe 'salir' para terminar.\n")

    # Bucle interactivo
    while True:
        frase_incompleta = input("Escribe tu frase incompleta: ").strip()

        if frase_incompleta.lower() == 'salir':
            print("¡Adiós! Gracias por chatear.")
            break
        
        if not frase_incompleta:
            continue

        # "Ingeniería de Prompt" (Prompt Engineering)
        # No solo le damos la frase, le damos una INSTRUCCIÓN.
        # Esto es lo que diferencia a los LLMs modernos.
        prompt = f"""
        Tu tarea es completar la siguiente frase de forma coherente y natural.
        Escribe solo la frase completa.

        Frase incompleta: "{frase_incompleta}..."
        """

        try:
            # 5. Generar la respuesta
            print("Generando texto...")
            response = model.generate_content(prompt)
            
            # 6. Mostrar la respuesta
            print(f"Respuesta de la IA: {response.text}\n")

        except Exception as e:
            print(f"Error al generar texto: {e}")

# --- Ejecutar el chat interactivo ---
if __name__ == "__main__":
    iniciar_autocompletador_avanzado()