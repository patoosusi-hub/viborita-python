import turtle
import time
import random

# Configuración de la ventana de juego
ventana = turtle.Screen()
ventana.title("Juego de la Viborita")
ventana.bgcolor("black")
ventana.setup(width=600, height=600)
ventana.tracer(0)  # Desactiva las actualizaciones automáticas de pantalla

# Cabeza de la viborita
cabeza = turtle.Turtle()
cabeza.speed(0)
cabeza.shape("square")
cabeza.color("green")
cabeza.penup()
cabeza.goto(0, 0)
cabeza.direction = "stop"

# Comida de la viborita
comida = turtle.Turtle()
comida.speed(0)
comida.shape("circle")
comida.color("red")
comida.penup()
comida.goto(0, 100)

# Cuerpo de la viborita (lista para almacenar los segmentos)
segmentos = []

# Marcador de puntuación
puntuacion = 0
puntuacion_alta = 0

texto = turtle.Turtle()
texto.speed(0)
texto.color("white")
texto.penup()
texto.hideturtle()
texto.goto(0, 260)
texto.write("Puntos: 0   Record: 0", align="center", font=("Courier", 20, "normal"))

# Funciones de movimiento
def arriba():
    if cabeza.direction != "down":
        cabeza.direction = "up"

def abajo():
    if cabeza.direction != "up":
        cabeza.direction = "down"

def izquierda():
    if cabeza.direction != "right":
        cabeza.direction = "left"

def derecha():
    if cabeza.direction != "left":
        cabeza.direction = "right"

def mover():
    if cabeza.direction == "up":
        y = cabeza.ycor()
        cabeza.sety(y + 20)
    if cabeza.direction == "down":
        y = cabeza.ycor()
        cabeza.sety(y - 20)
    if cabeza.direction == "left":
        x = cabeza.xcor()
        cabeza.setx(x - 20)
    if cabeza.direction == "right":
        x = cabeza.xcor()
        cabeza.setx(x + 20)

# Teclado - Vincular funciones con las flechas de dirección
ventana.listen()
ventana.onkeypress(arriba, "Up")
ventana.onkeypress(abajo, "Down")
ventana.onkeypress(izquierda, "Left")
ventana.onkeypress(derecha, "Right")

# Bucle principal del juego
while True:
    ventana.update()

    # 1. Colisión con los bordes de la pantalla
    if cabeza.xcor() > 280 or cabeza.xcor() < -280 or cabeza.ycor() > 280 or cabeza.ycor() < -280:
        time.sleep(1)
        cabeza.goto(0, 0)
        cabeza.direction = "stop"

        # Esconder los segmentos acumulados
        for segmento in segmentos:
            segmento.goto(1000, 1000)
        segmentos.clear()

        # Reiniciar puntuación
        puntuacion = 0
        texto.clear()
        texto.write(f"Puntos: {puntuacion}   Record: {puntuacion_alta}", align="center", font=("Courier", 20, "normal"))

    # 2. Colisión con la comida
    if cabeza.distance(comida) < 20:
        # Mover la comida a una posición aleatoria
        x = random.randint(-14, 14) * 20
        y = random.randint(-14, 14) * 20
        comida.goto(x, y)

        # Añadir un nuevo segmento al cuerpo
        nuevo_segmento = turtle.Turtle()
        nuevo_segmento.speed(0)
        nuevo_segmento.shape("square")
        nuevo_segmento.color("lightgreen")
        nuevo_segmento.penup()
        segmentos.append(nuevo_segmento)

        # Aumentar la puntuación
        puntuacion += 10
        if puntuacion > puntuacion_alta:
            puntuacion_alta = puntuacion
        
        texto.clear()
        texto.write(f"Puntos: {puntuacion}   Record: {puntuacion_alta}", align="center", font=("Courier", 20, "normal"))

    # 3. Mover el cuerpo de la viborita (en reversa)
    totSeg = len(segmentos)
    for i in range(totSeg - 1, 0, -1):
        x = segmentos[i - 1].xcor()
        y = segmentos[i - 1].ycor()
        segmentos[i].goto(x, y)

    # Mover el segmento 0 a la posición que tenía la cabeza
    if totSeg > 0:
        x = cabeza.xcor()
        y = cabeza.ycor()
        segmentos[0].goto(x, y)

    mover()

    # 4. Colisión con el propio cuerpo
    for segmento in segmentos:
        if segmento.distance(cabeza) < 20:
            time.sleep(1)
            cabeza.goto(0, 0)
            cabeza.direction = "stop"

            # Esconder los segmentos
            for seg in segmentos:
                seg.goto(1000, 1000)
            segmentos.clear()

            # Reiniciar puntuación
            puntuacion = 0
            texto.clear()
            texto.write(f"Puntos: {puntuacion}   Record: {puntuacion_alta}", align="center", font=("Courier", 20, "normal"))

    time.sleep(0.1)  # Controla la velocidad del juego