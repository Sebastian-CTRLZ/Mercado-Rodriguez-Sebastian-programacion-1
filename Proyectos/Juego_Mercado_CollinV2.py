## Nombre del juego: Trivia de Zenless Zone Zero CUGDL
## Integrantes:
## - Mercado Rodriguez Braulio Sebastian 222452258
## - Colin Olvera Ernesto 226150949
## Fecha: 26/11/2026
##Aclaraciones pertinentes: EL proyecto fue realizado en conjunto, el tema de la trivia se basa en el videojuego ZENLESS ZONE ZERO, el cual es un juego de rol de acción desarrollado por miHoYo. La trivia contiene preguntas relacionadas con la historia, personajes y mecánicas del juego.
## Cómo se juega: las respuestas se escriben en la consola y las imágenes se muestran en la ventana.

##CODIGO FUENTE DEL PROYECTO DE TRIVIA DE ZENLESS ZONE ZERO:

import os          ## Sirve para encontrar la carpeta de las imágenes
import random      ## Sirve para revolver las opciones de cada pregunta
import threading   ## Sirve para que la ventana no se congele mientras se usa input()

import pygame      ## Sirve para crear la ventana y mostrar las imágenes
from pygame import Rect  ## Rect se usa para crear rectángulos y botones

##Resolucion de la pantalla del juego:
WIDTH = 800 ##800p como prueba tecnica (La primera version fue en 1920x1080)
HEIGHT = 600 ##600p como prueba tecnica

##Constantes del juego (nunca cambian durante la partida):
VIDAS_INICIALES = 3
PUNTOS_ACIERTO = 100
PUNTOS_RACHA = 50
ACIERTOS_PARA_GANAR = 4
CARPETA_IMAGENES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "imagenes")
def esperar_inicio(boton_jugar):
    """Espera a que el usuario haga clic en JUGAR o presione ENTER en la ventana."""
    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                raise SystemExit
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                if boton_jugar.collidepoint(evento.pos):
                    return
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_RETURN:
                return
        pygame.display.flip()
        pygame.time.wait(30)


## DATOS DEL JUEGO (Aqui como tal esta nuestro codigo de la trivia, no mover o se rompe)


def cargar_preguntas():
    """Regresa la lista de preguntas de la trivia, en el orden en que se juegan."""
    return [
        {
            "texto": "¿Cómo se llama esta agente de orejas de zorro que pelea con una katana?",
            "opciones": ["Hoshimi Miyabi", "Zhu Yuan", "Ellen Joe", "Nicole Demara"],
            "correcta": "Hoshimi Miyabi",
            "imagen": "pregunta_1.webp",
        },
        {
            "texto": "Ella es Burnice White, la de los lanzallamas. ¿A qué facción pertenece?",
            "opciones": ["Sons of Calydon", "Section 6", "Victoria Housekeeping", "Cunning Hares"],
            "correcta": "Sons of Calydon",
            "imagen": "pregunta_2.webp",
        },
        {
            "texto": "Ella es Belle, protagonista junto a su hermano Wise. ¿Cuál es su trabajo secreto?",
            "opciones": ["Proxy", "Policía de Seguridad Pública", "Mayordoma", "Cantante"],
            "correcta": "Proxy",
            "imagen": "pregunta_3.webp",
        },
        {
            "texto": "¿En qué ciudad se desarrolla la historia de este juego?",
            "opciones": ["New Eridu", "Mondstadt", "Night City", "Midgar"],
            "correcta": "New Eridu",
            "imagen": "pregunta_4.webp",
        },
        {
            "texto": "¿Cómo se llama la agente de cabello blanco que aparece en esta imagen?",
            "opciones": ["Anby Demara", "Nekomata", "Soukaku", "Corin Wickes"],
            "correcta": "Anby Demara",
            "imagen": "pregunta_5.webp",
        },
    ]


def crear_marcador(total_preguntas):
    """Crea la matriz del marcador.

    Fila 0: número de pregunta.
    Fila 1: resultado ('?' pendiente, 'O' acierto, 'X' error).
    Fila 2: puntos ganados en cada pregunta.
    """
    numeros = []
    resultados = []
    puntos = []
    for indice in range(total_preguntas):
        numeros.append(indice + 1)
        resultados.append("?")
        puntos.append(0)
    return [numeros, resultados, puntos]



## VENTANA E IMÁGENES (No olvides poner la carpeta 'imagenes' en la misma carpeta que este archivo .py)
## Coreccion por parte de Collin Olvera: Agregale un while para que asi no te confundas, Sebas.

def dibujar_texto(ventana, texto, centro, tamano, color):
    """Dibuja un texto centrado y lo hace más pequeño si no cabe en la ventana."""
    fuente = pygame.font.Font(None, tamano)
    while fuente.size(texto)[0] > WIDTH - 20 and tamano > 16:
        tamano -= 2
        fuente = pygame.font.Font(None, tamano)
    superficie = fuente.render(texto, True, color)
    ventana.blit(superficie, superficie.get_rect(center=centro))


def calcular_tamano(ancho, alto, ancho_maximo, alto_maximo):
    """Regresa el ancho y alto para que una imagen quepa sin deformarse."""
    escala = min(ancho_maximo / ancho, alto_maximo / alto)
    return int(ancho * escala), int(alto * escala)


def dibujar_imagen(ventana, nombre_archivo, area):
    """Muestra una imagen centrada dentro del área indicada.

    Si el archivo falta o está dañado, avisa en pantalla y el juego continúa.
    """
    ruta = os.path.join(CARPETA_IMAGENES, nombre_archivo)
    try:
        imagen = pygame.image.load(ruta).convert_alpha()
    except (pygame.error, FileNotFoundError):
        print(f"Aviso: no se pudo cargar la imagen {nombre_archivo}")
        dibujar_texto(ventana, "(Imagen no disponible)", area.center, 40, "white")
        return

    tamano = calcular_tamano(imagen.get_width(), imagen.get_height(),
                             area.width, area.height)
    imagen = pygame.transform.smoothscale(imagen, tamano)
    posicion = imagen.get_rect(center=area.center)
    pygame.draw.rect(ventana, "white", posicion)  ## Fondo para imágenes transparentes
    ventana.blit(imagen, posicion)


def dibujar_inicio(ventana, boton_jugar):
    """Dibuja la pantalla de inicio."""
    dibujar_texto(ventana, "Trivia de Zenless Zone Zero CUGDL",
                  (WIDTH // 2, 200), 56, "white")
    pygame.draw.rect(ventana, "orange", boton_jugar)
    dibujar_texto(ventana, "JUGAR", boton_jugar.center, 40, "black")
    dibujar_texto(ventana, "Presiona ENTER en la consola",
                  (WIDTH // 2, 470), 32, "white")


def dibujar_pregunta(ventana, pregunta, encabezado):
    """Dibuja la imagen de la pregunta actual junto con el estado de la partida."""
    dibujar_texto(ventana, encabezado, (WIDTH // 2, 30), 36, "orange")
    dibujar_imagen(ventana, pregunta["imagen"], Rect((20, 60), (760, 480)))
    dibujar_texto(ventana, "Responde en la consola", (WIDTH // 2, 570), 32, "white")


def dibujar_final(ventana, tipo_final):
    """Dibuja la pantalla del final obtenido: 'bueno', 'empate' o 'malo'."""
    if tipo_final == "bueno":
        titulo = "¡FINAL BUENO! GANASTE"
        archivo = "finalBueno.jpg"
    elif tipo_final == "empate":
        titulo = "FINAL DE EMPATE"
        archivo = "final_de_empate.png"
    else:
        titulo = "FINAL MALO... PERDISTE"
        archivo = "final_malo.webp"

    dibujar_texto(ventana, titulo, (WIDTH // 2, 40), 56, "orange")
    dibujar_imagen(ventana, archivo, Rect((20, 90), (760, 450)))
    dibujar_texto(ventana, "Continúa en la consola", (WIDTH // 2, 570), 32, "white")


def draw(ventana, pantalla, boton_jugar=None, pregunta=None, encabezado="", tipo_final=""):
    """Limpia la ventana y dibuja la pantalla que corresponda."""
    ventana.fill("black")

    if pantalla == "inicio":
        dibujar_inicio(ventana, boton_jugar)
    elif pantalla == "pregunta":
        dibujar_pregunta(ventana, pregunta, encabezado)
    elif pantalla == "final":
        dibujar_final(ventana, tipo_final)

    pygame.display.flip()


##Aqui es donde el usario escribe en la consola para pedirle que juege (parece raro pero es para poder hacer debug)

def capturar_teclado(mensaje, respuesta):
    """Pide un texto con input() y lo guarda en la lista 'respuesta'."""
    try:
        respuesta.append(input(mensaje))
    except EOFError:  ## Pasa si el usuario presiona Ctrl+Z (Windows) o Ctrl+D
        respuesta.append("")


def leer_texto(mensaje):
    """Pide un texto en la consola sin que la ventana se congele.

    input() detiene el programa, por eso se ejecuta en un hilo aparte mientras
    este ciclo mantiene activa la ventana. Regresa el texto sin espacios sobrantes.
    """
    respuesta = []
    hilo = threading.Thread(target=capturar_teclado, args=(mensaje, respuesta), daemon=True)
    hilo.start()

    while hilo.is_alive():
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                print("\n(La ventana se cierra sola al terminar. Sigue en la consola.)")
        pygame.display.flip()
        pygame.time.wait(30)

    if len(respuesta) == 0:
        return ""
    return respuesta[0].strip()


def validar_opcion(texto, total_opciones):
    """Revisa si el texto es un número de opción válido.

    Regresa dos valores: el número (0 si no es válido) y el mensaje de error
    (vacío si es válido).
    """
    if texto == "":
        return 0, "No escribiste nada."
    elif not (texto.isascii() and texto.isdigit()):
        return 0, "Solo se aceptan números, sin letras, signos ni decimales."

    numero = int(texto) if len(texto) <= 3 else 0
    if numero < 1 or numero > total_opciones:
        return 0, f"Número fuera de rango. Elige del 1 al {total_opciones}."
    return numero, ""


def pedir_opcion(total_opciones):
    """Repite la pregunta hasta recibir una opción válida y la regresa."""
    while True:
        texto = leer_texto(f"Tu respuesta (1-{total_opciones}): ")
        numero, error = validar_opcion(texto, total_opciones)
        if error != "":
            print(f"  >> {error}")
            continue
        return numero


def pedir_si_o_no(mensaje):
    """Pide 's' o 'n' hasta que sea válido. Regresa True si la respuesta es sí."""
    while True:
        texto = leer_texto(mensaje).lower()
        if texto == "s" or texto == "si" or texto == "sí":
            return True
        elif texto == "n" or texto == "no":
            return False
        print("  >> Opción no válida. Escribe s (sí) o n (no).")


## LÓGICA DEL JUEGO (Maestra use un tutorial de youtube para copiar esta logica, pero adapete las variables al juego)


def mostrar_reglas(total_preguntas):
    """Imprime en la consola las reglas del juego."""
    reglas = [
        f"La trivia tiene {total_preguntas} preguntas con 4 opciones cada una.",
        "Responde escribiendo el número de la opción y presiona ENTER.",
        f"Empiezas con {VIDAS_INICIALES} vidas; cada error te quita una.",
        f"Cada acierto vale {PUNTOS_ACIERTO} puntos.",
        f"Desde el segundo acierto seguido ganas {PUNTOS_RACHA} puntos extra.",
        f"FINAL BUENO: terminas con {ACIERTOS_PARA_GANAR} aciertos o más.",
        f"FINAL DE EMPATE: terminas con {ACIERTOS_PARA_GANAR - 1} aciertos.",
        "FINAL MALO: te quedas sin vidas.",
    ]

    print("\n" + "=" * 60)
    print("TRIVIA DE ZENLESS ZONE ZERO CUGDL".center(60))
    print("=" * 60)
    for numero, regla in enumerate(reglas, start=1):
        print(f"{numero}. {regla}")
    print("=" * 60)
    print("Las imágenes aparecen en la ventana; las respuestas van aquí.")


def mostrar_marcador(marcador):
    """Imprime la matriz del marcador usando ciclos anidados."""
    etiquetas = ["Pregunta ", "Resultado", "Puntos   "]
    print()
    for fila in range(len(marcador)):
        print(etiquetas[fila], end=" |")
        for columna in range(len(marcador[fila])):
            print(f"{str(marcador[fila][columna]):^5}|", end="")
        print()


def calcular_puntos(es_correcta, racha):
    """Regresa los puntos que se ganan según el acierto y la racha actual."""
    if not es_correcta:
        return 0
    elif racha >= 2:
        return PUNTOS_ACIERTO + PUNTOS_RACHA
    return PUNTOS_ACIERTO


def determinar_final(aciertos, vidas):
    """Regresa el tipo de final: 'bueno', 'empate' o 'malo'."""
    if vidas <= 0:
        return "malo"
    elif aciertos >= ACIERTOS_PARA_GANAR:
        return "bueno"
    return "empate"


def hacer_pregunta(pregunta):
    """Muestra una pregunta en la consola y regresa True si se respondió bien."""
    opciones = pregunta["opciones"][:]  ## Copia para no modificar la lista original
    random.shuffle(opciones)

    print("\n" + pregunta["texto"])
    for numero, opcion in enumerate(opciones, start=1):
        print(f"  {numero}) {opcion}")

    eleccion = pedir_opcion(len(opciones))
    return opciones[eleccion - 1] == pregunta["correcta"]


def jugar_partida(ventana, preguntas):
    """Ejecuta una partida completa.

    Regresa el puntaje, los aciertos y las vidas restantes.
    """
    puntaje = 0
    aciertos = 0
    racha = 0
    vidas = VIDAS_INICIALES
    turno = 0
    marcador = crear_marcador(len(preguntas))

    ##Ciclo principal del juego: un turno por pregunta
    while turno < len(preguntas):
        pregunta = preguntas[turno]
        encabezado = (f"Pregunta {turno + 1}/{len(preguntas)}   "
                      f"Vidas: {vidas}   Puntos: {puntaje}")
        draw(ventana, "pregunta", pregunta=pregunta, encabezado=encabezado)

        print("\n" + "-" * 60)
        print(encabezado)
        es_correcta = hacer_pregunta(pregunta)

        if es_correcta:
            aciertos += 1
            racha += 1
            marcador[1][turno] = "O"
            print("¡CORRECTO!")
        else:
            vidas -= 1
            racha = 0
            marcador[1][turno] = "X"
            print(f"INCORRECTO. La respuesta era: {pregunta['correcta']}")

        puntos_ganados = calcular_puntos(es_correcta, racha)
        puntaje += puntos_ganados
        marcador[2][turno] = puntos_ganados
        turno += 1

        mostrar_marcador(marcador)
        print(f"Vidas: {vidas}   Puntos: {puntaje}")

        if vidas == 0:
            print("\nTe quedaste sin vidas...")
            break

        if turno < len(preguntas):
            leer_texto("\nPresiona ENTER para la siguiente pregunta...")

    return puntaje, aciertos, vidas


def mostrar_final(ventana, puntaje, aciertos, vidas, total_preguntas):
    """Muestra el final obtenido en la consola y en la ventana."""
    tipo_final = determinar_final(aciertos, vidas)
    leer_texto("\nPresiona ENTER para descubrir tu final...")
    draw(ventana, "final", tipo_final=tipo_final)

    print("\n" + "=" * 60)
    if tipo_final == "bueno":
        print("¡FINAL BUENO! Eres todo un experto de New Eridu. ¡Ganaste!")
    elif tipo_final == "empate":
        print("FINAL DE EMPATE. Sobreviviste, pero todavía puedes mejorar.")
    else:
        print("FINAL MALO. La Cavidad te atrapó. ¡Perdiste!")
    print(f"Aciertos: {aciertos} de {total_preguntas}")
    print(f"Puntaje final: {puntaje}")
    print("=" * 60)


def main():
    """Organiza el programa: prepara la ventana y controla las partidas."""
    pygame.init()
    ventana = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Trivia de Zenless Zone Zero CUGDL")

    boton_jugar = Rect((300, 350), (200, 70))  ## Rect se usa para crear los botones.
    preguntas = cargar_preguntas()
    jugar_de_nuevo = True

    try:
        while jugar_de_nuevo:
            draw(ventana, "inicio", boton_jugar=boton_jugar)  ##Aqui inicia.
            mostrar_reglas(len(preguntas))
            leer_texto("\nPresiona ENTER para JUGAR...")

            puntaje, aciertos, vidas = jugar_partida(ventana, preguntas)
            mostrar_final(ventana, puntaje, aciertos, vidas, len(preguntas))

            jugar_de_nuevo = pedir_si_o_no("\n¿Quieres jugar otra vez? (s/n): ")

        print("\n¡Gracias por jugar!")
        leer_texto("Presiona ENTER para salir...")
    except KeyboardInterrupt:  ## Pasa si el usuario presiona Ctrl+C
        print("\n\nJuego interrumpido. ¡Hasta pronto!")
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()  ##Inicia el juego