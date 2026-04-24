import pygame 
import random

pygame.init()

# size of tetris board
cols=15
rows=20
cells=30
info_panel = 200 
WIDTH = cols*cells + info_panel
HEIGHT = rows*cells

#colours(R,G,B)
black = (10,10,20)
gray = (40,40,55)
white = (230,230,240)
dark_gray = (25,25,35)

peice_colors = {
    'I': (46, 204, 113),
    'O': (231, 76, 60),
    'T': (26, 188, 156),
    'S': (241, 196, 15),
    'Z': (230, 126, 34),
    'J': (52, 152, 219),
    'L': (155, 89, 182),
}

shapes = {
    'I': [
        [[1, 1, 1, 1]],       
        [[1], [1], [1], [1]]  
    ],
    'O': [
        [[1, 1],
         [1, 1]]
    ],
    'T': [
        [[0, 1, 0],
         [1, 1, 1]],
        [[1, 0],
         [1, 1],
         [1, 0]],
        [[1, 1, 1],
         [0, 1, 0]],
        [[0, 1],
         [1, 1],
         [0, 1]]
    ],
    'S': [
        [[0, 1, 1],
         [1, 1, 0]],
        [[1, 0],
         [1, 1],
         [0, 1]],
    ],
    'Z': [
        [[1, 1, 0],
         [0, 1, 1]],
        [[0, 1],
         [1, 1],
         [1, 0]],
    ],
    'J': [
        [[1, 0, 0],
         [1, 1, 1]],
        [[1, 1],
         [1, 0],
         [1, 0]],
        [[1, 1, 1],
         [0, 0, 1]],
        [[0, 1],
         [0, 1],
         [1, 1]],
    ],
    'L': [
        [[0, 0, 1],
         [1, 1, 1]],
        [[1, 0],
         [1, 0],
         [1, 1]],
        [[1, 1, 1],
         [1, 0, 0]],
        [[1, 1],
         [0, 1],
         [0, 1]],
    ]
}

class Block:
    def __init__(self):
        self.shape = random.choice(list(shapes.keys()))
        self.rotations = shapes[self.shape]
        self.rot_idx = 0
        self.type = self.rotations[self.rot_idx]
        self.color = peice_colors[self.shape]

        # new block
        self.x = cols//2 - len(self.type[0])//2
        self.y = 0

    # movement of blocks
    def move(self, x, y):
        self.x += x
        self.y += y
    
    def rotate(self):
        self.rot_idx += 1

        if self.rot_idx == len(self.rotations):
            self.rot_idx=0
        
        self.type = self.rotations[self.rot_idx]

class Tetris:
    def __init__(self):
        self.field = [[0 for j in range(cols)] for i in range(rows)]
        self.block = Block()
        self.score = 0
        self.game_over = False
    
    def new_block(self):
        self.block = Block()
        if self.check_collision():
            self.game_over = True
        
    def check_collision(self):
        for i in range(len(self.block.type)):
            for j in range(len(self.block.type[i])):
                if self.block.type[i][j]:
                    x = self.block.x + j
                    y = self.block.y + i

                    if x < 0 or x >= cols or y >= rows:
                        return True
                    if y >= 0 and self.field[y][x]:
                        return True
        return False
    
    def freeze(self):
        for i in range(len(self.block.type)):
            for j in range(len(self.block.type[i])):
                if self.block.type[i][j]:
                    x = self.block.x + j
                    y = self.block.y + i
                    self.field[y][x] = self.block.color

        self.clear_lines()
        self.new_block()
    
    def clear_lines(self):
        new_field = []
        lines = 0

        for row in self.field:
            if 0 not in row:
                lines += 1
            else:
                new_field.append(row)

        while len(new_field) < rows:
            new_field.insert(0, [0] * cols)

        self.field = new_field
        self.score += lines * 100
    
    def move_down(self):
        self.block.y += 1
        if self.check_collision():
            self.block.y -= 1
            self.freeze()

    def move_side(self, dx):
        self.block.x += dx
        if self.check_collision():
            self.block.x -= dx

    def rotate_block(self):
        old_shape = self.block.type
        self.block.rotate()
        if self.check_collision():
            self.block.type = old_shape

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Simple Tetris")

icon = pygame.image.load("my_logo.png")   
pygame.display.set_icon(icon) 


clock = pygame.time.Clock()
game = Tetris()

fall_time = 0
pause = False

overlay = pygame.Surface((WIDTH, HEIGHT))
overlay.set_alpha(180)   # transparency (0–255)
overlay.fill((0, 0, 0))  # black color

running = True
while running:
    screen.fill(black)
    fall_time += clock.get_rawtime()
    clock.tick(60)

    if not pause and not game.game_over:
        # Falling speed
        if fall_time > 200:
            game.move_down()
            fall_time = 0
        
        # fast drop
        keys = pygame.key.get_pressed()
        if keys[pygame.K_DOWN]:
            game.move_down()

    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                game.move_side(-1)
            if event.key == pygame.K_RIGHT:
                game.move_side(1)
            if event.key == pygame.K_UP:
                game.rotate_block()
            if event.key == pygame.K_p:
                pause = not pause   # pause
            if event.key == pygame.K_r:
                if game.game_over:
                    game = Tetris()   # restart game
                    fall_time = 0
                    pause = False
            if event.key == pygame.K_SPACE:
                while not game.check_collision():
                    game.block.y += 1
                game.block.y -= 1
                game.freeze()

    # Draw board
    for i in range(rows):
        for j in range(cols):
            if game.field[i][j]:
                pygame.draw.rect(screen, game.field[i][j],
                                 [j*cells, i*cells, cells, cells])
            pygame.draw.rect(screen, gray,
                             [j*cells, i*cells, cells, cells], 1)

    # Draw current block
    for i in range(len(game.block.type)):
        for j in range(len(game.block.type[i])):
            if game.block.type[i][j]:
                pygame.draw.rect(screen, game.block.color,
                                 [(game.block.x + j)*cells,
                                  (game.block.y + i)*cells,
                                  cells, cells])
    
    # Draw panel background
    pygame.draw.rect(screen, dark_gray,(cols*cells, 0, info_panel, HEIGHT))

    font = pygame.font.SysFont("Arial", 20)

    # SCORE
    score_text = font.render("Score: " + str(game.score), True, white)
    screen.blit(score_text, (cols*cells + 20, 40))

    # CONTROLS
    controls = [
        "CONTROLS:",
        "Left / Right - Move",
        "Up - Rotate",
        "Down - Fast Drop",
        "Space - Hard Drop",
        "P - Pause"
    ]

    for i in range(len(controls)):
        text = font.render(controls[i], True, white)

        screen.blit(text, (cols*cells + 20, 120 + i*25))
    
    if pause:
        screen.blit(overlay, (0, 0)) #dark effect

        font = pygame.font.SysFont("Impact", 30)
        text = font.render("PAUSED", True, white)
        screen.blit(text, (cols*cells//2 - 60, HEIGHT//2))

    # Game Over
    if game.game_over:
        screen.blit(overlay, (0, 0)) #dark effect

        font = pygame.font.SysFont("Impact", 40)
        text = font.render("GAME OVER", True, (255,0,0))
        screen.blit(text, (cols*cells//2 - 80, 250))

        font = pygame.font.SysFont("Aerial Black", 30)
        score_text = font.render("Score: " + str(game.score), True, white)
        screen.blit(score_text, (cols*cells//2 - 35, HEIGHT//2))

        small = pygame.font.SysFont("Arial", 20)
        restart_text = small.render("Press R to Restart", True, white)
        screen.blit(restart_text, (cols*cells//2 - 50, HEIGHT//2 + 45))


    pygame.display.flip()

pygame.quit()
    

