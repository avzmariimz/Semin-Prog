import pygame
import random
import numpy as np

# Inicializar Pygame
pygame.init()

# Tamaño de la ventana
WIDTH, HEIGHT = 500, 600
TILE_SIZE = 30
GRID_WIDTH, GRID_HEIGHT = 10, 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tetris")

# Colores
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
COLORS = [
    (255, 0, 0),      # I
    (0, 255, 0),      # J
    (0, 0, 255),      # L
    (255, 255, 0),    # O
    (255, 0, 255),    # S
    (0, 255, 255),    # T
    (255, 128, 0),    # Z
]

# Formas de las piezas (tetrominós)
SHAPES = [
    [[1, 1, 1, 1]],                  # I
    [[1, 1, 1], [0, 0, 1]],         # J
    [[1, 1, 1], [1, 0, 0]],         # L
    [[1, 1], [1, 1]],               # O
    [[0, 1, 1], [1, 1, 0]],         # S
    [[0, 1, 0], [1, 1, 1]],         # T
    [[1, 1, 0], [0, 1, 1]],         # Z
]

# Matriz de la cuadrícula
grid = np.zeros((GRID_HEIGHT, GRID_WIDTH), dtype=int)

# Clase Pieza
class Piece:
    def __init__(self):
        self.shape_index = random.randint(0, len(SHAPES) - 1)
        self.shape = SHAPES[self.shape_index]
        self.color = COLORS[self.shape_index]
        self.x = GRID_WIDTH // 2 - len(self.shape[0]) // 2
        self.y = 0

    def rotate(self):
        self.shape = [list(row) for row in zip(*self.shape[::-1])]

    def move(self, dx, dy):
        self.x += dx
        self.y += dy

    def get_coords(self):
        coords = []
        for i, row in enumerate(self.shape):
            for j, cell in enumerate(row):
                if cell:
                    coords.append((self.y + i, self.x + j))
        return coords

# Función para verificar colisión
def collision(piece, grid):
    for y, x in piece.get_coords():
        if y < 0 or y >= GRID_HEIGHT or x < 0 or x >= GRID_WIDTH:
            return True
        if grid[y][x]:
            return True
    return False

# Función para fijar la pieza en la cuadrícula
def lock_piece(piece, grid):
    for y, x in piece.get_coords():
        grid[y][x] = piece.shape_index + 1

# Función para borrar filas completas
def clear_rows(grid):
    lines_cleared = 0
    for y in range(GRID_HEIGHT - 1, -1, -1):
        if all(grid[y]):
            grid[y:y] = [np.zeros(GRID_WIDTH, dtype=int)]
            lines_cleared += 1
    return lines_cleared

# Dibujar la cuadrícula y la pieza
def draw_grid(screen, grid, piece):
    screen.fill(BLACK)

    # Dibujar cuadrícula
    for y in range(GRID_HEIGHT):
        for x in range(GRID_WIDTH):
            pygame.draw.rect(
                screen,
                WHITE,
                (x * TILE_SIZE + 50, y * TILE_SIZE + 50, TILE_SIZE, TILE_SIZE),
                1
            )
            if grid[y][x]:
                color_index = grid[y][x] - 1
                pygame.draw.rect(
                    screen,
                    COLORS[color_index],
                    (x * TILE_SIZE + 50, y * TILE_SIZE + 50, TILE_SIZE, TILE_SIZE),
                )

    # Dibujar pieza actual
    if piece:
        for y, x in piece.get_coords():
            if 0 <= x < GRID_WIDTH and 0 <= y < GRID_HEIGHT:
                pygame.draw.rect(
                    screen,
                    piece.color,
                    (x * TILE_SIZE + 50, y * TILE_SIZE + 50, TILE_SIZE, TILE_SIZE),
                )

    # Dibujar borde exterior
    pygame.draw.rect(
        screen,
        WHITE,
        (50, 50, GRID_WIDTH * TILE_SIZE, GRID_HEIGHT * TILE_SIZE),
        2
    )

# Bucle principal
clock = pygame.time.Clock()
fall_time = 0
fall_speed = 500  # milisegundos
current_piece = Piece()
score = 0
game_over = False

running = True
while running:
    delta_time = clock.get_rawtime()
    fall_time += delta_time

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN and not game_over:
            if event.key == pygame.K_LEFT:
                current_piece.move(-1, 0)
                if collision(current_piece, grid):
                    current_piece.move(+1, 0)

            elif event.key == pygame.K_RIGHT:
                current_piece.move(+1, 0)
                if collision(current_piece, grid):
                    current_piece.move(-1, 0)

            elif event.key == pygame.K_DOWN:
                current_piece.move(0, +1)
                if collision(current_piece, grid):
                    current_piece.move(0, -1)
                    lock_piece(current_piece, grid)
                    lines = clear_rows(grid)
                    score += lines * 100
                    current_piece = Piece()
                    if collision(current_piece, grid):
                        game_over = True

            elif event.key == pygame.K_UP:
                backup = current_piece.shape[:]
                current_piece.rotate()
                if collision(current_piece, grid):
                    current_piece.shape = backup

    if fall_time >= fall_speed and not game_over:
        fall_time = 0
        current_piece.move(0, +1)
        if collision(current_piece, grid):
            current_piece.move(0, -1)
            lock_piece(current_piece, grid)
            lines = clear_rows(grid)
            score += lines * 100
            current_piece = Piece()
            if collision(current_piece, grid):
                game_over = True

    draw_grid(screen, grid, current_piece)

    # Mostrar score
    font = pygame.font.SysFont('Arial', 24)
    text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (10, 10))

    if game_over:
        text = font.render("GAME OVER", True, (255, 0, 0))
        screen.blit(text, (WIDTH // 2 - 70, HEIGHT // 2))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()