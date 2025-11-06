def sistema_inteligente_basico():
    # Diccionario con las preguntas y sus respuestas
    # Las claves son las preguntas (en minúsculas) y los valores son las respuestas.
    conocimiento = {
        "¿quién eres?": "Soy un sistema de respuesta básico, programado para contestar estas pocas preguntas.",
        "¿cuál es la capital de francia?": "La capital de Francia es París.",
        "¿qué hora es?": "Lo siento, como sistema básico, no tengo acceso a la hora actual. ¡Pero espero que sea una buena hora!",
    }

    print("Hola, soy un sistema inteligente muy básico. Puedes preguntarme:")
    print("1. ¿Quién eres?")
    print("2. ¿Cuál es la capital de Francia?")
    print("3. ¿Qué hora es?")
    print("Escribe 'salir' para terminar.")
    
    # Bucle principal para interactuar con el usuario
    while True:
        # Pide la entrada del usuario
        # lower: convierte el texto en minúsculas
        # strip: borra espacios en blanco y otros caracterres al principio y final
        pregunta = input("\nTu pregunta: ").strip().lower()

        # Verifica si el usuario quiere salir
        if pregunta == 'salir':
            print("¡Adiós! Ha sido un placer conversar.")
            break
        
        # Busca la respuesta en el diccionario
        # Si la pregunta no existe, devuelve la respuesta por defecto
        respuesta = conocimiento.get(pregunta, "Lo siento, no tengo respuesta para esa pregunta. Por favor, intenta con una de las opciones predefinidas.")
        
        # Imprime la respuesta
        print(f"Respuesta: {respuesta}")

# Ejecuta la función
sistema_inteligente_basico()