# Juego de la Serpiente (Snake) - Lógica de Programación

Proyecto universitario de **Lógica de Programación (1er Semestre)** desarrollado por **Martin Pacheco**. Consiste en la implementación progresiva del clásico videojuego *Snake*, aplicando el diseño previo mediante diagramas de Casos de Uso, Diagramas de Flujo y Arquitectura por Capas (MVC).

## Entorno de Desarrollo
* **Lenguaje:** Python 3.
* **Librería gráfica:** `tkinter` (ya viene instalada dentro de Python).
* **Editor (IDE):** Visual Studio Code.

## Estructura del Repositorio
* `diagramas/`: Diagramas de funcionalidad (Casos de Uso y Flujo) y Arquitectura por Capas (MVC).
* `codigo/`:
  * `avance_paso1.py`: Avance inicial (Paso 1) con la creación de la ventana, el tablero, la serpiente inicial de 3 cuadritos y la primera manzana estática.
  * `avance_paso2.py`: Avance actual (Paso 2) con movimiento automático, control de dirección, crecimiento y puntaje en vivo.

## Estado Actual del Desarrollo (Avance Paso 2)
El programa en `codigo/avance_paso2.py` ya implementa las funcionalidades principales bajo las 3 capas del diagrama MVC:
1. **Capa Controlador:** Captura las flechas del teclado y teclas `W`, `A`, `S`, `D` (`lector_de_teclas`), bloqueando giros prohibidos de 180°, y coordina el avance automático cada 150 ms (`reloj_del_juego`).
2. **Capa Modelo:** Mueve la serpiente añadiendo una nueva cabeza y conservando o borrando la cola según corresponda, genera manzanas en espacios libres sin caer sobre el cuerpo, suma +10 puntos y detecta choques contra las paredes.
3. **Capa Vista:** Dibuja los bordes del tablero, la serpiente, la manzana roja, el marcador superior de puntos y el aviso simple de fin del juego.

### Pendiente para la Versión Final
* Detección de choque contra el propio cuerpo de la serpiente.
* Teclas de Pausa (`P` / `Espacio`) y Reinicio (`R` / `Enter`).
* Marcador de récord máximo durante la partida.
* Velocidad progresiva y manzana especial dorada (+20 puntos).

## Cómo ejecutar el avance actual
1. Abre la carpeta del proyecto en **Visual Studio Code**.
2. Asegúrate de tener **Python 3** instalado.
3. Ejecuta en la terminal:
   ```bash
   python codigo/avance_paso2.py
## Cómo ejecutar el programa
1. Abre la carpeta del proyecto en **Visual Studio Code**.
2. Asegúrate de tener **Python 3** instalado.
3. Ejecuta en la terminal:
   ```bash
   python codigo/snake_final.py
