import turtle
import time

# Crear ventana
ventana = turtle.Screen()
ventana.bgcolor("white")

# Crear tortuga
tortuga = turtle.Turtle()
tortuga.speed(1)

# Ocultar tortuga
tortuga.hideturtle()

# Crear nueva tortuga para escribir
texto = turtle.Turtle()
texto.hideturtle()
texto.penup()
texto.goto(-120, -50)

# Texto que aparecerá letra por letra
mensaje = "Te amo Rubith esta esta la primera pagina de mi amorcito ❤️"

texto_actual = ""

for letra in mensaje:
    texto_actual += letra
    
    # Limpiar texto anterior
    texto.clear()
    
    # Escribir nuevo texto
    texto.write(texto_actual, font=("Arial", 20, "bold"))
    
    # Espera entre letras
    time.sleep(0.2)

# Mantener ventana abierta
ventana.exitonclick()