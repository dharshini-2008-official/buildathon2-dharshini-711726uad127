import pygame
import random
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Ball")
clock = pygame.time.Clock()
paddle = pygame.Rect(350, 550, 100, 20)
ball = pygame.Rect(random.randint(0, WIDTH - 20), 0, 20, 20)
ball_speed = 5
running = True
while running:
    # EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        paddle.x -= 7
    if keys[pygame.K_RIGHT]:
        paddle.x += 7
    # UPDATE
    ball.y += ball_speed
    if paddle.colliderect(ball):
        ball.topleft = (random.randint(0, WIDTH - 20), 0)

    if ball.top > HEIGHT:
        ball.topleft = (random.randint(0, WIDTH - 20), 0)
    if ball.top > HEIGHT:
        ball.y = 0
    # DRAW
    screen.fill((20, 20, 35))
    pygame.draw.rect(screen, (255, 255, 255), paddle)
    pygame.draw.ellipse(screen, (255, 200, 0), ball)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()