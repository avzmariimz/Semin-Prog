import tkinter as tk
import random

# Configuración
ANCHO = 300
ALTO = 600
TAM = 30
COLUMNAS = ANCHO // TAM
FILAS = ALTO // TAM

# Formas de Tetris
FORMAS = [
    [[1, 1, 1, 1]],  # I
    [[1, 1],
     [1, 1]],        # O
    [[0, 1, 0],
     [1, 1, 1]],     # T
    [[1, 0, 0],
     [1, 1, 1]],     # L
    [[0, 0, 1],
     [1, 1, 1]],     # J
    [[1, 1, 0],
     [0, 1, 1]],     # S
    [[0, 1, 1],
     [1, 1, 0]]      # Z
]

colores = ["cyan", "yellow", "purple", "orange", "blue", "green", "red"]

class Tetris:
    def __init__(self, root):
        self.root = root
        self.canvas = tk.Canvas(root, width=ANCHO, height=ALTO, bg="black")
        self.canvas.pack()

        self.tablero = [[0]*COLUMNAS for _ in range(FILAS)]
        self.nueva_pieza()

        self.root.bind("<Left>", self.izquierda)
        self.root.bind("<Right>", self.derecha)
        self.root.bind("<Down>", self.abajo)
        self.root.bind("<Up>", self.rotar)

        self.actualizar()

    def nueva_pieza(self):
        self.forma = random.choice(FORMAS)
        self.color = random.choice(colores)
        self.x = COLUMNAS // 2
        self.y = 0

    def dibujar(self):
        self.canvas.delete("all")

        # Dibujar tablero
        for y in range(FILAS):
            for x in range(COLUMNAS):
                if self.tablero[y][x]:
                    self.canvas.create_rectangle(
                        x*TAM, y*TAM, (x+1)*TAM, (y+1)*TAM,
                        fill=self.tablero[y][x], outline="gray"
                    )

        # Dibujar pieza actual
        for i, fila in enumerate(self.forma):
            for j, val in enumerate(fila):
                if val:
                    self.canvas.create_rectangle(
                        (self.x+j)*TAM, (self.y+i)*TAM,
                        (self.x+j+1)*TAM, (self.y+i+1)*TAM,
                        fill=self.color, outline="white"
                    )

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

    def fijar_pieza(self):
        for i, fila in enumerate(self.forma):
            for j, val in enumerate(fila):
                if val:
                    self.tablero[self.y+i][self.x+j] = self.color

        self.limpiar_lineas()
        self.nueva_pieza()

    def limpiar_lineas(self):
        nueva = [fila for fila in self.tablero if any(v == 0 for v in fila)]
        while len(nueva) < FILAS:
            nueva.insert(0, [0]*COLUMNAS)
        self.tablero = nueva

    def rotar(self, event=None):
        nueva = list(zip(*self.forma[::-1]))
        if not self.colision(forma=nueva):
            self.forma = nueva

    def izquierda(self, event):
        if not self.colision(dx=-1):
            self.x -= 1

    def derecha(self, event):
        if not self.colision(dx=1):
            self.x += 1

    def abajo(self, event):
        if not self.colision(dy=1):
            self.y += 1

    def actualizar(self):
        if not self.colision(dy=1):
            self.y += 1
        else:
            self.fijar_pieza()

        self.dibujar()
        self.root.after(500, self.actualizar)


root = tk.Tk()
root.title("Tetris en Python")

juego = Tetris(root)

root.mainloop()