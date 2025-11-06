import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

# --- 1. Datos de Entrenamiento ---
# (X, y) -> (Frase de ejemplo, Categoría)
# ¡Mientras más ejemplos, más inteligente será el modelo!

DATOS_ENTRENAMIENTO = [
    # Categoría 'reinicio'
    ("mi pc se bloqueó", "reinicio"),
    ("mi pc no responde", "reinicio"),
    ("la pantalla de la pc está congelada", "reinicio"),
    ("mi pc no me deja escribir", "reinicio"),
    
    # Categoría 'externos'
    ("el mouse no funciona", "externos"),
    ("mi usb no se lee", "externos"),
    ("no se escribe con el teclado", "externos"),
    ("el touch no funciona", "externos"),
    
    # Categoría 'red'
    ("mi pc no se conecta a la red", "red"),
    ("mi pc no ve otras pcs", "red"),
    ("no funciona la LAN", "red"),
    ("no funciona el WiFi", "red"),

    # Categoría 'ventiladores'
    ("mi pc está muy caliente", "ventiladores"),
    ("la temperatura es muy elevada", "ventiladores"),
    ("el ventilador hace mucho ruido", "ventiladores"),
    ("se calienta mucho", "ventiladores"),

    # Categoría 'virus'
    ("creo que tengo un virus", "virus"),
    ("mi pc está muy lenta", "virus"),
    ("me salió un programa malicioso", "virus"),
    ("cómo escaneo mi computadora", "virus"),

    # Categoría 'reinstalar'
    ("nada funciona", "reinstalar"),
    ("ya intenté todo", "reinstalar"),
    ("cuál es la solución final", "reinstalar"),
    ("no queda", "reinstalar"),
]

# Separamos los datos en X (frases) e y (categorías)
X_entrenamiento = [dato[0] for dato in DATOS_ENTRENAMIENTO]
y_entrenamiento = [dato[1] for dato in DATOS_ENTRENAMIENTO]


# --- 2. Base de Respuestas ---
# Ahora las respuestas están separadas de las palabras clave.
# El modelo predecirá la CLAVE ('virus') y nosotros buscaremos la respuesta.

RESPUESTAS = {
    "reinicio": "A veces, un simple reinicio puede resolver el problema. Presiona el botón de apagado y luego vuelve a encenderla.",
    "externos": "Desconecta todos los dispositivos externos, como USB, discos duros externos, etc.",
    "red": "Usa el cmd para que en la consola utilices la instrucción ipconfig /? para ver que comando puede ayudarte.",
    "ventiladores": "Asegúrate de que los ventiladores estén funcionando correctamente y no estén obstruidos.",
    "virus": "Utiliza un software antivirus para escanear tu sistema en busca de malware.",
    "reinstalar": "Si nada funciona, es posible que debas restaurar el sistema a un punto anterior o que necesites reinstalar el sistema operativo.",
    "desconocido": "Lo siento, no tengo información sobre eso. Intenta reformular tu pregunta con otras palabras."
}


# --- 3. Entrenamiento del Modelo ---

def entrenar_modelo():
    """
    Crea un "pipeline" que primero vectoriza el texto (TF-IDF)
    y luego entrena un clasificador (Naive Bayes).
    """
    print("Entrenando modelo de IA... (esto solo pasa una vez)")
    
    # Creamos el pipeline que encadena varios pasos de procesamiento y un modelo final en un solo objeto
    modelo_pipeline = Pipeline([
        
        ('vectorizer', TfidfVectorizer(stop_words=['de', 'mi', 'el', 'la', 'y', 'con'])), # Ignora palabras comunes
        ('classifier', MultinomialNB(alpha=0.1)) # alpha es un parámetro de ajuste
    ])
    
    # Entrenamos el modelo con nuestros datos
    modelo_pipeline.fit(X_entrenamiento, y_entrenamiento)
    
    print("¡Modelo entrenado y listo!\n")
    return modelo_pipeline

# --- 4. Bucle Interactivo (con IA) ---

def iniciar_chat_ia(modelo):
    """
    Inicia el chat que usa el modelo entrenado para predecir.
    """
    # Umbral de confianza: Si el modelo no está al menos 30% seguro,
    # dirá que no sabe la respuesta.
    UMBRAL_CONFIANZA = 0.30 
    
    print("--- Sistema de Diagnóstico de PC (Versión IA) ---")
    print("Hola, describe tu problema. Escribe 'salir' para terminar.\n")
    
    while True:
        pregunta = input("Tu pregunta: ").strip().lower()
        
        if pregunta == 'salir':
            print("\nSistema: ¡Espero haberte ayudado! Adiós.")
            break
        
        if not pregunta:
            continue

        # --- El "Cerebro" de IA ---
        
        # 1. Obtenemos las probabilidades de cada categoría
        probabilidades = modelo.predict_proba([pregunta])[0]
        
        # 2. Vemos cuál es la probabilidad más alta
        max_probabilidad = np.max(probabilidades)
        
        if max_probabilidad >= UMBRAL_CONFIANZA:
            # 3. Si la confianza es suficiente, obtenemos la categoría
            indice_prediccion = np.argmax(probabilidades)
            categoria_predicha = modelo.classes_[indice_prediccion]
            
            # 4. Buscamos la respuesta en nuestra base de respuestas
            respuesta = RESPUESTAS.get(categoria_predicha)
        else:
            # 5. Si el modelo no está seguro, da la respuesta por defecto
            respuesta = RESPUESTAS["desconocido"]
            
        print(f"Sistema (Confianza: {max_probabilidad*100:.1f}%): {respuesta}\n")


# --- Ejecución ---
if __name__ == "__main__":
    # 1. Entrenamos el modelo
    mi_modelo_ia = entrenar_modelo()
    
    # 2. Iniciamos el chat con el modelo ya entrenado
    iniciar_chat_ia(mi_modelo_ia)