# Juego de la Serpiente (Snake) - Lógica de Programación

Proyecto universitario de **Lógica de Programación (1er Semestre)** desarrollado por **Martin Pacheco**. Consiste en la implementación del clásico videojuego *Snake*, aplicando el análisis previo mediante diagramas de Casos de Uso, Diagramas de Flujo y Arquitectura por Capas (MVC).

## Entorno de Desarrollo
* **Lenguaje:** Python 3.
* **Librería gráfica:** `tkinter` (ya viene instalada dentro de Python).
* **Editor (IDE):** Visual Studio Code.

## Estructura del Repositorio
* `diagramas/`: Diagramas de funcionalidad (Casos de Uso y Flujo) y Arquitectura por Capas (MVC).
* `codigo/`:
  * `avance_paso1.py`: Avance inicial con la creación de la ventana, el tablero, la serpiente inicial de 3 cuadritos y la primera manzana.
  * `snake_final.py`: Juego completo estructurado bajo las 3 capas del diagrama MVC (Controlador, Modelo y Vista).

## Arquitectura Aplicada (MVC)
1. **Capa Controlador:** Captura las teclas del jugador (`Lector de Teclas`), bloquea giros prohibidos de 180° y controla el ritmo automático (`Reloj del Juego`).
2. **Capa Modelo:** Gestiona el movimiento y crecimiento de la serpiente, genera manzanas en espacios libres, revisa choques contra paredes o el propio cuerpo y actualiza el puntaje y estado.
3. **Capa Vista:** Dibuja los bordes del tablero, la serpiente, las manzanas, el marcador superior y los mensajes de pausa o *Game Over*.

## Controles del Juego
* **Moverse:** Flechas del teclado o teclas `W`, `A`, `S`, `D`.
* **Pausar / Reanudar:** Tecla `P` o `Barra Espaciadora`.
* **Reiniciar tras perder:** Tecla `R` o `Enter`.

## Funcionalidades Adicionales
* **Manzana dorada:** Aparece de forma aleatoria (1 de cada 5 manzanas) y otorga **+20 puntos** en lugar de 10.
* **Velocidad progresiva:** El ritmo del juego aumenta gradualmente cada vez que la serpiente come una manzana.
* **Marcador con récord:** Registra la puntuación más alta lograda durante la sesión.

## Cómo ejecutar el programa
1. Abre la carpeta del proyecto en **Visual Studio Code**.
2. Asegúrate de tener **Python 3** instalado.
3. Ejecuta en la terminal:
   ```bash
   python codigo/snake_final.py
