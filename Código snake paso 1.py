import tkinter as tk

# --- CONFIGURACIÓN BÁSICA DEL TABLERO ---
ANCHO = 400
ALTO = 400
CUADRO = 20

# --- CREAR LA VENTANA PRINCIPAL (CAPA VISTA) ---
ventana = tk.Tk()
ventana.title("Juego de la Serpiente - Avance Paso 1")
ventana.resizable(False, False)

# Creamos el lienzo negro donde dibujaremos el juego
tablero = tk.Canvas(ventana, width=ANCHO, height=ALTO, bg="black")
tablero.pack()

# --- DATOS INICIALES (CAPA MODELO) ---
# Lista con las posiciones (X, Y) de los 3 cuadritos iniciales
serpiente = [(100, 100), (80, 100), (60, 100)]
manzana = (240, 100)


def dibujar_avance():
    """Dibuja la manzana y los 3 cuadritos iniciales de la serpiente."""
    # Dibujar la manzana roja
    x_m, y_m = manzana
    tablero.create_oval(
        x_m, y_m, x_m + CUADRO, y_m + CUADRO,
        fill="red", outline=""
    )

    # Bucle para recorrer cada cuadrito de la serpiente
    for i, (x, y) in enumerate(serpiente):
        # Condicional: si es el primer cuadrito (índice 0), es la cabeza
        if i == 0:
            color = "lime"   # Verde brillante para la cabeza
        else:
            color = "green"  # Verde normal para el cuerpo

        tablero.create_rectangle(
            x, y, x + CUADRO, y + CUADRO,
            fill=color, outline="black"
        )


dibujar_avance()
ventana.mainloop()