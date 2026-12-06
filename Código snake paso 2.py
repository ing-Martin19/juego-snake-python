import tkinter as tk
import random

# ==========================================================
# CONFIGURACIÓN DEL TABLERO
# ==========================================================
ANCHO = 400
ALTO = 400
CUADRO = 20
VELOCIDAD = 150  # Ritmo fijo por ahora (en el final irá aumentando)


# ==========================================================
# 2. CAPA MODELO (El Cerebro y las Reglas)
#    Módulos avanzados: Serpiente, Manzana, Choques (básico), Puntos
# ==========================================================
serpiente = [(100, 100), (80, 100), (60, 100)]
direccion = "Derecha"
nueva_direccion = "Derecha"
manzana = (240, 100)
puntos = 0
juego_activo = True


# --- Módulo: Manzana ---
def crear_nueva_manzana():
    """Ubica una nueva manzana al azar sin caer encima de la serpiente."""
    global manzana

    # Bucle repetitivo: repite hasta hallar una casilla libre
    while True:
        x = random.randint(1, (ANCHO // CUADRO) - 2) * CUADRO
        y = random.randint(1, (ALTO // CUADRO) - 2) * CUADRO
        if (x, y) not in serpiente:
            manzana = (x, y)
            break
    # PENDIENTE: Agregar manzana dorada de +20 puntos en la versión final


# --- Módulo: Choques (versión inicial: solo paredes) ---
def revisar_choques(nueva_cabeza):
    """Por ahora revisa si la cabeza tocó los bordes del tablero."""
    x, y = nueva_cabeza
    choco_pared = (x < 0 or x >= ANCHO or y < 0 or y >= ALTO)
    # PENDIENTE: Agregar revisión de choque contra su propio cuerpo
    return choco_pared


# --- Módulo: Serpiente y Puntos ---
def actualizar_movimiento_modelo():
    """Mueve la serpiente 1 paso, revisa paredes y verifica si comió."""
    global direccion, puntos, juego_activo

    direccion = nueva_direccion
    cabeza_x, cabeza_y = serpiente[0]

    # Condicionales para calcular la nueva coordenada de la cabeza
    if direccion == "Arriba":
        cabeza_y -= CUADRO
    elif direccion == "Abajo":
        cabeza_y += CUADRO
    elif direccion == "Izquierda":
        cabeza_x -= CUADRO
    elif direccion == "Derecha":
        cabeza_x += CUADRO

    nueva_cabeza = (cabeza_x, cabeza_y)

    # Revisar si chocó contra la pared
    if revisar_choques(nueva_cabeza):
        juego_activo = False
        return

    # Truco lógico de cola: agregamos nueva cabeza al inicio
    serpiente.insert(0, nueva_cabeza)

    # Si tocó la manzana, suma puntos y NO borra la cola (crece)
    if nueva_cabeza == manzana:
        puntos += 10
        crear_nueva_manzana()
    else:
        # Si no comió, borra la última colita para avanzar
        serpiente.pop()


# ==========================================================
# 3. CAPA VISTA (Lo que se ve en Pantalla)
#    Módulos: Dibujar Tablero y Dibujar Marcador
# ==========================================================
ventana = tk.Tk()
ventana.title("Juego de la Serpiente - Avance Paso 2")
ventana.resizable(False, False)

etiqueta_marcador = tk.Label(
    ventana,
    text="Puntos: 0   (Avance en desarrollo)",
    font=("Arial", 12, "bold"),
    bg="#1a202c",
    fg="white",
    pady=6
)
etiqueta_marcador.pack(fill="x")

tablero = tk.Canvas(ventana, width=ANCHO, height=ALTO, bg="black", highlightthickness=0)
tablero.pack()


# --- Módulo: Dibujar Marcador ---
def dibujar_marcador():
    """Muestra los puntos actuales en la parte superior."""
    etiqueta_marcador.config(text=f"Puntos: {puntos}   (Avance en desarrollo)")
    # PENDIENTE: Mostrar récord máximo y aviso de [PAUSA]


# --- Módulo: Dibujar Tablero ---
def dibujar_tablero():
    """Limpia la pantalla y pinta paredes, manzana y serpiente."""
    tablero.delete("all")

    # 1. Pintar paredes del tablero
    tablero.create_rectangle(2, 2, ANCHO - 2, ALTO - 2, outline="#4a5568", width=4)

    # 2. Pintar la manzana roja
    x_m, y_m = manzana
    tablero.create_oval(
        x_m + 2, y_m + 2, x_m + CUADRO - 2, y_m + CUADRO - 2,
        fill="red", outline=""
    )

    # 3. Bucle para pintar cada cuadrito de la serpiente
    for i, (x, y) in enumerate(serpiente):
        color = "lime" if i == 0 else "green"
        tablero.create_rectangle(
            x, y, x + CUADRO, y + CUADRO,
            fill=color, outline="black"
        )

    # 4. Aviso simple si chocó con la pared
    if not juego_activo:
        tablero.create_text(
            ANCHO // 2, ALTO // 2,
            text=f"FIN DEL JUEGO\nPuntos: {puntos}",
            fill="red", font=("Arial", 16, "bold"), justify="center"
        )


# ==========================================================
# 1. CAPA CONTROLADOR (Recibe Órdenes)
#    Módulos: Lector de Teclas y Reloj del Juego
# ==========================================================

# --- Módulo: Lector de Teclas ---
def lector_de_teclas(evento):
    """Lee las flechas y bloquea giros prohibidos de 180 grados."""
    global nueva_direccion

    tecla = evento.keysym

    if tecla in ("Up", "w", "W") and direccion != "Abajo":
        nueva_direccion = "Arriba"
    elif tecla in ("Down", "s", "S") and direccion != "Arriba":
        nueva_direccion = "Abajo"
    elif tecla in ("Left", "a", "A") and direccion != "Derecha":
        nueva_direccion = "Izquierda"
    elif tecla in ("Right", "d", "D") and direccion != "Izquierda":
        nueva_direccion = "Derecha"
    # PENDIENTE: Agregar teclas de Pausa (P) y Reinicio (R)


# --- Módulo: Reloj del Juego ---
def reloj_del_juego():
    """Marca el ritmo de avance y coordina al Modelo y a la Vista."""
    if not juego_activo:
        return

    # El Controlador ordena al Modelo mover la serpiente
    actualizar_movimiento_modelo()
    # La Vista dibuja los datos actualizados
    dibujar_marcador()
    dibujar_tablero()

    # Bucle temporal: vuelve a llamar al reloj cada 150 ms
    ventana.after(VELOCIDAD, reloj_del_juego)


# Conectamos el teclado y arrancamos el reloj
ventana.bind("<KeyPress>", lector_de_teclas)
dibujar_tablero()
reloj_del_juego()
ventana.mainloop()