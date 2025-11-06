# --- Base de Conocimiento
# Cada entrada tiene palabras clave (keywords) y una respuesta.

BASE_DE_CONOCIMIENTO = [
    {
        'keywords': ['bloqueo', 'bloqueada', 'parada', 'detenida', 'no deja escribir'],
        'respuesta': 'A veces, un simple reinicio puede resolver el problema. Presiona el botón de apagado y luego vuelve a encenderla.'
    },
    {
        'keywords': ['usb', 'teclado', 'mouse', 'touch', 'disco duro externo'],
        'respuesta': 'Desconecta todos los dispositivos externos, como USB, discos duros externos, etc.'
    },
    {
        'keywords': ['red', 'remoto', 'WiFi', 'LAN', 'conexión de red'],
        'respuesta': 'Usa el cmd para que en la consola utilices la instrucción ipconfig /? para ver que comando puede ayudarte.'
    },
    {
        'keywords': ['ventiladores', 'caliente', 'calentamiento', 'se calienta'],
        'respuesta': 'Asegúrate de que los ventiladores estén funcionando correctamente y no estén obstruidos.'
    },
    {
        'keywords': ['virus', 'malware', 'lentitud', 'antivirus', 'se alenta'],
        'respuesta': 'Utiliza un software antivirus para escanear tu sistema en busca de malware.'
    },
    {
        'keywords': ['no queda', 'nada sirvió', 'sigue sin funcionar'],
        'respuesta': 'Si el problema comenzó recientemente, intenta restaurar el sistema a un punto anterior.'
    },
]

def sistema_experto_diagnostico(pregunta_usuario, base_conocimiento):
    """
    Motor de inferencia simple:
    Busca la respuesta con la mayor cantidad de palabras clave 
    que coincidan con el planteamiento del usuario.
    """
    
    # Limpiar y separar la pregunta del usuario en palabras (encadenamiento de métodos)
    palabras_pregunta = set(pregunta_usuario.lower().replace(',', '').split())
    # lower: convierte el texto en minúsculas
    # replace: reemplaza texto, en este caso , por nada
    # split: separa la frase en palabras
    # set: genera una estructura donde se eliminan las palabras repetidas
    
    mejor_respuesta = "Lo siento, no tengo información sobre eso. Intenta reformular tus palabras clave."
    max_coincidencias = 0
    
    # Iterar sobre la base de conocimiento
    for item in base_conocimiento:
         # Creamos un set vacío para rellenarlo. MODIFICACIÓN
        palabras_clave_item = set()
        # Iteramos por cada keyword (que puede ser una palabra o una frase). MODIFICACIÓN
        for frase_clave in item['keywords']:
            # Dividimos la frase_clave en palabras y las añadimos al set. MODIFICACIÓN
            palabras_sueltas = frase_clave.lower().split()
            palabras_clave_item.update(palabras_sueltas)
        
        coincidencias = len(palabras_pregunta.intersection(palabras_clave_item))
        # intersection: crea un nuevo conjunto con la o las palabras que hayan coincidido (intersección)
        # len: arroja la longitud del nuevo conjunto (número de palabras)
        
        # Si este item tiene más coincidencias que el mejor anterior, se actualiza
        if coincidencias > 0 and coincidencias > max_coincidencias:
            max_coincidencias = coincidencias
            mejor_respuesta = item['respuesta']
            
    # Si no hubo ninguna coincidencia (max_coincidencias sigue en 0),
    # se devuelve el mensaje por defecto.
    return mejor_respuesta

def iniciar_chat_diagnostico():
    """
    Función principal que inicia el bucle interactivo 
    para chatear con el sistema de diagnóstico.
    """
    
    print("--- Sistema de Diagnóstico de PC Bloqueada ---")
    print("Hola, estoy aquí para ayudarte. Intenta describir tu problema con palabras clave.")
    print("Escribe 'salir' en cualquier momento para terminar la sesión.\n")
    
    # Bucle principal interactivo
    while True:
        # 1. Obtener la pregunta del usuario
        pregunta = input("Tus palabras clave: ").strip()
        
        # 2. Revisar si el usuario quiere salir
        if pregunta.lower() == 'salir':
            print("\nSistema: ¡Espero haberte ayudado! Adiós.")
            break
            
        # 3. Procesar la pregunta y obtener una respuesta
        respuesta = sistema_experto_diagnostico(pregunta, BASE_DE_CONOCIMIENTO)
        
        # 4. Mostrar la respuesta
        print(f"Sistema: {respuesta}\n")

# --- Ejecutar el chat interactivo ---
if __name__ == "__main__": # forma estándar en Python de ejecutar la función principal
    iniciar_chat_diagnostico()