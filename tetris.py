import pygame
import random
import time

pygame.init()

# ========= SETTINGS =========
WIDTH, HEIGHT = 600, 400
BLOCK = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake with Power-Ups")

clock = pygame.time.Clock()
FONT = pygame.font.SysFont("consolas", 22)

# Colors
BLACK = (0,0,0)
WHITE = (255,255,255)
GREEN = (0,255,0)
RED = (255,0,0)
BLUE = (0,0,255)
YELLOW = (255,255,0)

# ========= FUNCTIONS =========
def draw_snake(snake):
    for block in snake:
        pygame.draw.rect(screen, GREEN, (*block, BLOCK, BLOCK))

def message(text, y):
    msg = FONT.render(text, True, WHITE)
    screen.blit(msg, (20, y))

# ========= MAIN =========
def main():
    snake = [(100, 100)]
    direction = "RIGHT"

    food = (random.randrange(0, WIDTH, BLOCK),
            random.randrange(0, HEIGHT, BLOCK))

    # Power-ups
    speed_up = None
    slow_down = None
    multiplier = None

    score = 0
    speed = 10
    multiplier_active = False
    power_timer = 0

    running = True
    while running:
        clock.tick(speed)
        screen.fill(BLACK)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                if event.key == pygame.K_LEFT and direction != "RIGHT":
                    direction = "LEFT"
                if event.key == pygame.K_RIGHT and direction != "LEFT":
                    direction = "RIGHT"
                if event.key == pygame.K_UP and direction != "DOWN":
                    direction = "UP"
                if event.key == pygame.K_DOWN and direction != "UP":
                    direction = "DOWN"

        # Move snake
        x, y = snake[0]
        if direction == "LEFT":
            x -= BLOCK
        if direction == "RIGHT":
            x += BLOCK
        if direction == "UP":
            y -= BLOCK
        if direction == "DOWN":
            y += BLOCK

        head = (x, y)
        snake.insert(0, head)

        # Collision with wall or self
        if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT or head in snake[1:]:
            break

        # Eat food
        if head == food:
            score += 10 * (2 if multiplier_active else 1)
            food = (random.randrange(0, WIDTH, BLOCK),
                    random.randrange(0, HEIGHT, BLOCK))

            # Random power-up spawn
            choice = random.choice(["speed", "slow", "multi", None])
            if choice == "speed":
                speed_up = food
                power_timer = time.time()
            elif choice == "slow":
                slow_down = food
                power_timer = time.time()
            elif choice == "multi":
                multiplier = food
                power_timer = time.time()
        else:
            snake.pop()

        # Power-up effects
        if speed_up and head == speed_up:
            speed = 18
            speed_up = None
            power_timer = time.time()

        if slow_down and head == slow_down:
            speed = 6
            slow_down = None
            power_timer = time.time()

        if multiplier and head == multiplier:
            multiplier_active = True
            multiplier = None
            power_timer = time.time()

        # Reset power-ups after 5 seconds
        if time.time() - power_timer > 5:
            speed = 10
            multiplier_active = False

        # Draw everything
        draw_snake(snake)
        pygame.draw.rect(screen, RED, (*food, BLOCK, BLOCK))
        if speed_up:
            pygame.draw.rect(screen, BLUE, (*speed_up, BLOCK, BLOCK))
        if slow_down:
            pygame.draw.rect(screen, WHITE, (*slow_down, BLOCK, BLOCK))
        if multiplier:
            pygame.draw.rect(screen, YELLOW, (*multiplier, BLOCK, BLOCK))

        message(f"Score: {score}", 10)
        message("Blue: Speed | White: Slow | Yellow: x2", 40)

        pygame.display.update()

    pygame.quit()

if __name__ == "__main__":
    main()
