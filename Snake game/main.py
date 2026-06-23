import pygame
import random
import sys

pygame.init()

# ================= CONFIG =================
WIDTH, HEIGHT = 800, 600
GRID = 20

FPS = 20

BG = (210, 180, 140)
PURPLE = (128, 0, 128)
RED = (255, 0, 0)
GRAY = (60, 60, 60)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Pro - Stable Edition")
clock = pygame.time.Clock()

font = pygame.font.SysFont("Arial", 24)
big_font = pygame.font.SysFont("Arial", 48)


# ================= UTIL =================
def random_grid_pos():
    return (
        random.randint(0, WIDTH // GRID - 1) * GRID,
        random.randint(0, HEIGHT // GRID - 1) * GRID
    )


# ================= GAME RESET =================
def reset():
    snake = [(300, 300)]
    direction = (GRID, 0)

    food = random_grid_pos()

    obstacles = [random_grid_pos() for _ in range(8)]

    score = 0
    return snake, direction, food, obstacles, score


# ================= GAME OVER =================
def game_over(score):
    while True:
        screen.fill(BLACK)

        t1 = big_font.render("GAME OVER", True, WHITE)
        t2 = font.render(f"Score: {score}", True, WHITE)
        t3 = font.render("Press R = Restart", True, WHITE)
        t4 = font.render("Press Q = Quit", True, WHITE)

        screen.blit(t1, (260, 200))
        screen.blit(t2, (330, 270))
        screen.blit(t3, (300, 340))
        screen.blit(t4, (310, 380))

        pygame.display.update()

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()

                if e.key == pygame.K_r:
                    return


# ================= MAIN =================
snake, direction, food, obstacles, score = reset()

running = True

while running:
    clock.tick(FPS)

    # ================= INPUT =================
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False

        if e.type == pygame.KEYDOWN:
            # ❗防止反向瞬杀
            if e.key == pygame.K_LEFT and direction != (GRID, 0):
                direction = (-GRID, 0)
            if e.key == pygame.K_RIGHT and direction != (-GRID, 0):
                direction = (GRID, 0)
            if e.key == pygame.K_UP and direction != (0, GRID):
                direction = (0, -GRID)
            if e.key == pygame.K_DOWN and direction != (0, -GRID):
                direction = (0, GRID)

    # ================= MOVE =================
    head_x, head_y = snake[0]
    dx, dy = direction
    new_head = (head_x + dx, head_y + dy)

    snake.insert(0, new_head)

    # ================= FOOD =================
    if new_head == food:
        score += 100
        food = random_grid_pos()
        # ❗防止食物刷在蛇身上
        while food in snake:
            food = random_grid_pos()
    else:
        snake.pop()

    # ================= COLLISION =================

    x, y = new_head

    # ❗边界反弹
    if x < 0:
        snake[0] = (0, y)
        direction = (GRID, 0)
    if x >= WIDTH:
        snake[0] = (WIDTH - GRID, y)
        direction = (-GRID, 0)
    if y < 0:
        snake[0] = (x, 0)
        direction = (0, GRID)
    if y >= HEIGHT:
        snake[0] = (x, HEIGHT - GRID)
        direction = (0, -GRID)

    # 障碍物
    if new_head in obstacles:
        game_over(score)
        snake, direction, food, obstacles, score = reset()

    # 自撞
    if new_head in snake[1:]:
        game_over(score)
        snake, direction, food, obstacles, score = reset()

    # ================= DRAW =================
    screen.fill(BG)

    # food
    pygame.draw.rect(screen, RED, (*food, GRID, GRID))

    # obstacles
    for ob in obstacles:
        pygame.draw.rect(screen, GRAY, (*ob, GRID, GRID))

    # snake
    for s in snake:
        pygame.draw.rect(screen, PURPLE, (*s, GRID, GRID))

    # score
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()