def simple_triage(user_text: str) -> str:
    t = user_text.lower()

    danger_keywords = [
        "humo",
        "olor a gasolina",
        "huele a gasolina",
        "aceite rojo",
        "luz de aceite",
        "temperatura roja",
        "luz de temperatura",
        "se calienta mucho",
        "sobrecalienta mucho",
        "fuga grande",
        "charco grande",
        "chispas",
        "explosión",
        "se apagó en marcha",
    ]

    if any(k in t for k in danger_keywords):
        return (
            "🔴 URGENTE (seguridad primero)\n"
            "1) Detén el auto en un lugar seguro y apaga el motor si es posible.\n"
            "2) Si hay humo u olor fuerte a gasolina, NO abras el cofre y aléjate.\n"
            "3) Considera pedir grúa.\n\n"
            "Para orientarte: ¿qué ocurre exactamente?\n"
            "- ¿Humo/vapor? ¿olor a gasolina? ¿charco debajo? ¿luz roja de aceite o temperatura?"
        )

    if ("no enciende" in t) or ("no prende" in t) or ("no arranca" in t) or ("no da marcha" in t):
        return (
            "Entendido: *no enciende*.\n"
            "Responde estas preguntas y te guío:\n"
            "1) Al girar la llave/encender, ¿suena 'clic-clic', gira lento o no suena nada?\n"
            "2) ¿Las luces del tablero prenden normal o se ven débiles?\n"
            "3) ¿Es automático o manual?\n"
            "4) ¿Se encendió antes la luz de batería o check engine?\n\n"
            "Tip: si el tablero se ve débil y suena clic-clic, suele ser batería baja."
        )

    if ("se calienta" in t) or ("sobrecalienta" in t) or ("temperatura" in t) or ("se sobrecalienta" in t):
        return (
            "Entendido: *se calienta / sobrecalienta*.\n"
            "⚠️ Si la aguja sube mucho o hay luz roja de temperatura: detente y apaga el motor.\n"
            "NO abras el depósito/radiador en caliente.\n\n"
            "Para orientar el diagnóstico dime:\n"
            "1) ¿Pasa en tráfico, en carretera o siempre?\n"
            "2) ¿Sale vapor por el cofre?\n"
            "3) ¿El ventilador del radiador se escucha cuando se calienta?\n"
            "4) ¿Ves fuga verde/rosado o hueles anticongelante dulce?"
        )

    if ("freno" in t) or ("frenos" in t) or ("pedal" in t) or ("no frena" in t) or ("abs" in t):
        return (
            "Entendido: *problema de frenos*.\n"
            "🔴 Si el pedal se va al fondo o el auto NO frena bien: NO lo conduzcas, busca asistencia.\n\n"
            "Para ubicar el problema dime:\n"
            "1) ¿El pedal está esponjoso, duro o se va al fondo?\n"
            "2) ¿Vibra el volante al frenar?\n"
            "3) ¿Se oye chillido o metal con metal?\n"
            "4) ¿Se prendió luz de freno o ABS?"
        )

    if ("ruido" in t) or ("chirrido" in t) or ("golpeteo" in t) or ("traqueteo" in t) or ("tronido" in t):
        return (
            "Entendido: *ruido extraño*.\n"
            "Dime:\n"
            "1) ¿Cuándo suena? (al encender / acelerar / frenar / girar)\n"
            "2) ¿Cómo suena? (chirrido, golpeteo, traqueteo, tronido)\n"
            "3) ¿De qué lado lo escuchas? (izq/der/delante/atrás)\n"
            "4) ¿Empeora con el tiempo o aparece solo a cierta velocidad?"
        )

    if ("vibra" in t) or ("vibración" in t) or ("tiembla" in t):
        return (
            "Entendido: *vibración*.\n"
            "Para ubicarlo dime:\n"
            "1) ¿Vibra al frenar, al acelerar o a cierta velocidad constante?\n"
            "2) ¿Se siente en el volante, asiento o todo el coche?\n"
            "3) ¿Empezó después de un bache o cambio de llantas?\n"
            "4) ¿Se enciende alguna luz en el tablero?"
        )

    if ("check engine" in t) or ("luz de motor" in t) or ("tablero" in t) or ("testigo" in t) or ("batería" in t):
        return (
            "Entendido: *luz en el tablero*.\n"
            "Dime cuál luz es:\n"
            "- Check Engine (motor)\n"
            "- Batería\n"
            "- Aceite (roja)\n"
            "- Temperatura (roja)\n"
            "- ABS / Frenos\n\n"
            "¿El auto se comporta normal o notas falla (tironea, pierde potencia, se apaga)?"
        )

    return (
        "Para ayudarte mejor, dime el síntoma principal (puedes escribir una letra):\n"
        "A) No enciende\n"
        "B) Se calienta\n"
        "C) Frenos\n"
        "D) Ruidos\n"
        "E) Vibración\n"
        "F) Luces del tablero / Check Engine\n\n"
        "Y dime si hay humo, olor fuerte o fuga visible."
    )
