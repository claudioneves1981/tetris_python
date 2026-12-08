import pygame, random

pygame.init()

screen = pygame.display.set_mode((300, 600))
pygame.display.set_caption("Tetris")
clock = pygame.time.Clock()

board = [[0]* 10 for _ in range(20)]

shapes = [
    [[1,1,1,1]],
    [[1,1],[1,1]],
    [[0,1,0],[1,1,1]],
    [[1,0],[1,0],[1,1]],
    [[0,1],[0,1],[1,1]],
    [[0,1,1],[1,1,0]],
    [[1,1,0],[0,1,1]]
]

colors = ["cyan", "yellow", "purple", "blue", "orange", "green", "red"]

def new_piece():
    i = random.randrange(len(shapes))
    return shapes[i], i, 3, 0


piece, color, x, y = new_piece()

def valid(shape, px, py):

    for r, row in enumerate(shape):
        for c, cell in enumerate(row):
            if cell:
                nx, ny = px + c, py + r
                if not (0 <= nx < 10 and 0 <= ny < 20):
                    return False
                if board[ny][nx]:
                    return False
    return True


running = True
timer = 0
game_over = False
score = 0
lines_cleared = 0
lines = 0


while running:
    timer += clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN and not game_over:
            if (event.key == pygame.K_LEFT and valid(piece, x-1, y)):
                x -= 1
            if (event.key == pygame.K_RIGHT and valid(piece, x+1, y)):
                x += 1
            if (event.key == pygame.K_DOWN and valid(piece, x, y+1)):   
                y += 1
            if (event.key == pygame.K_UP):
                rotated = list(zip(*piece[::-1]))
                if valid(rotated, x, y):
                    piece = rotated

    if timer >= 400 and not game_over:
        timer = 0
        if valid(piece, x, y+1):
            y += 1
        else:
            for r, row in enumerate(piece):
                for c, cell in enumerate(row):
                    if cell:
                        board[y+r][x+c] = color + 1

            lines = len([row for row in board if all(row)])
            score += lines * 100
            board = [row for row in board if not all(row)]
            score += 10
            pygame.display.set_caption(f"Tetris - Score: {score}")
            

            while len(board) < 20:
                board.insert(0, [0]*10)
               

            piece, color, x, y = new_piece()
            if not valid(piece, x, y):  
                game_over = True
                pygame.display.set_caption(f"Tetris - Game Over! Final Score: {score}")

    screen.fill("black")
    for r, row in enumerate(board):
        for c, cell in enumerate(row):
            if cell:
                pygame.draw.rect(screen, colors[cell-1], (c*30, r*30, 29, 29))

    if not game_over:
        for r, row in enumerate(piece):
            for c, cell in enumerate(row):
                if cell:
                    pygame.draw.rect(screen, colors[color], ((x+c)*30, (y+r)*30, 29, 29))

    pygame.display.flip()
    
    