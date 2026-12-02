import tkinter as tk
import random

ANCHO = 300
ALTO = 600
TAM = 30

COLUMNAS = ANCHO // TAM
FILAS = ALTO // TAM

FORMAS = [
    ([[1,1,1,1]], "cyan"),
    ([[1,1],[1,1]], "yellow"),
    ([[0,1,0],[1,1,1]], "purple"),
    ([[1,0,0],[1,1,1]], "orange"),
    ([[0,0,1],[1,1,1]], "blue"),
    ([[1,1,0],[0,1,1]], "green"),
    ([[0,1,1],[1,1,0]], "red")
]

class Tetris:
    def __init__(self, root):
        self.root = root
        self.canvas = tk.Canvas(root, width=ANCHO, height=ALTO, bg="#111")
        self.canvas.pack()

        # Controles
        self.root.bind("<Left>", self.izquierda)
        self.root.bind("<Right>", self.derecha)
        self.root.bind("<Down>", self.abajo)
        self.root.bind("<Up>", self.rotar)
        self.root.bind("<p>", self.pausar)
        self.root.bind("<r>", self.reiniciar)

        self.reiniciar()

    def reiniciar(self, event=None):
        self.tablero = [[0]*COLUMNAS for _ in range(FILAS)]
        self.score = 0
        self.lineas = 0
        self.nivel = 1

        self.game_over = False
        self.pausado = False

        self.velocidad = 500  # velocidad inicial real

        self.nueva_pieza()
        self.loop()

    def pausar(self, event=None):
        if not self.game_over:
            self.pausado = not self.pausado

    def nueva_pieza(self):
        self.forma, self.color = random.choice(FORMAS)
        self.x = COLUMNAS // 2 - len(self.forma[0])//2
        self.y = 0

        if self.colision():
            self.game_over = True

    def dibujar_bloque(self, x, y, color):
        px = x * TAM
        py = y * TAM

        self.canvas.create_rectangle(px+3, py+3, px+TAM, py+TAM, fill="#000", outline="")
        self.canvas.create_rectangle(px, py, px+TAM-3, py+TAM-3,
                                     fill=color, outline="white", width=2)

    def dibujar(self):
        self.canvas.delete("all")

        # tablero
        for y in range(FILAS):
            for x in range(COLUMNAS):
                if self.tablero[y][x]:
                    self.dibujar_bloque(x, y, self.tablero[y][x])

        # pieza actual
        for i, fila in enumerate(self.forma):
            for j, val in enumerate(fila):
                if val:
                    self.dibujar_bloque(self.x+j, self.y+i, self.color)

        # score
        self.canvas.create_text(10, 10, anchor="nw",
                                text=f"Puntos: {self.score}",
                                fill="white", font=("Arial", 14, "bold"))

        # nivel
        self.canvas.create_text(10, 30, anchor="nw",
                                text=f"Nivel: {self.nivel}",
                                fill="white", font=("Arial", 12))

        # PAUSA
        if self.pausado:
            self.canvas.create_text(ANCHO//2, ALTO//2,
                                    text="PAUSA",
                                    fill="yellow",
                                    font=("Arial", 26, "bold"))

        # GAME OVER
        if self.game_over:
            self.canvas.create_text(ANCHO//2, ALTO//2,
                                    text="GAME OVER",
                                    fill="red",
                                    font=("Arial", 24, "bold"))
            self.canvas.create_text(ANCHO//2, ALTO//2 + 40,
                                    text="Presiona R para reiniciar",
                                    fill="white",
                                    font=("Arial", 12))

    def colision(self, dx=0, dy=0, forma=None):
        if forma is None:
            forma = self.forma

        for i, fila in enumerate(forma):
            for j, val in enumerate(fila):
                if val:
                    nx = self.x + j + dx
                    ny = self.y + i + dy

                    if nx < 0 or nx >= COLUMNAS or ny >= FILAS:
                        return True
                    if ny >= 0 and self.tablero[ny][nx]:
                        return True
        return False

    def fijar(self):
        for i, fila in enumerate(self.forma):
            for j, val in enumerate(fila):
                if val:
                    self.tablero[self.y+i][self.x+j] = self.color

        self.limpiar_lineas()
        self.nueva_pieza()

    def limpiar_lineas(self):
        nuevas = []
        lineas_eliminadas = 0

        for fila in self.tablero:
            if all(fila):
                lineas_eliminadas += 1
            else:
                nuevas.append(fila)

        for _ in range(lineas_eliminadas):
            nuevas.insert(0, [0]*COLUMNAS)

        self.tablero = nuevas

        # puntaje estilo Tetris real
        if lineas_eliminadas == 1:
            self.score += 100
        elif lineas_eliminadas == 2:
            self.score += 300
        elif lineas_eliminadas == 3:
            self.score += 500
        elif lineas_eliminadas >= 4:
            self.score += 800

        # niveles
        self.lineas += lineas_eliminadas
        self.nivel = self.lineas // 10 + 1

        # velocidad progresiva
        self.velocidad = max(100, 500 - (self.nivel - 1) * 40)

    def rotar(self, event=None):
        if self.game_over or self.pausado: return
        nueva = list(zip(*self.forma[::-1]))
        if not self.colision(forma=nueva):
            self.forma = nueva

    def izquierda(self, event):
        if self.game_over or self.pausado: return
        if not self.colision(dx=-1):
            self.x -= 1

    def derecha(self, event):
        if self.game_over or self.pausado: return
        if not self.colision(dx=1):
            self.x += 1

    def abajo(self, event):
        if self.game_over or self.pausado: return
        if not self.colision(dy=1):
            self.y += 1

    def loop(self):
        if not self.game_over and not self.pausado:
            if not self.colision(dy=1):
                self.y += 1
            else:
                self.fijar()

        self.dibujar()
        self.root.after(self.velocidad, self.loop)


root = tk.Tk()
root.title("Tetris PRO+")

game = Tetris(root)

root.mainloop()