import pygame
import random
import sys

pygame.init()

# Настройки экрана
size = WIDTH, HEIGHT = 700, 500
screen = pygame.display.set_mode(size)
pygame.display.set_caption("My Game")

# Цвета
BLACK = (0, 0, 0)
GREEN = (23, 120, 29)
BLUE = (55, 109, 173)
RED = (255, 0, 0)

class Player:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 30, 30)
        self.vel_y = 0
        self.speed = 5

    def handle_keys(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]: # Влево
            self.rect.x -= self.speed
        if keys[pygame.K_d]: # Вправо
            self.rect.x += self.speed
        if keys[pygame.K_w]: # Вверх
            self.rect.y -= self.speed
        if keys[pygame.K_s]: # Вниз
            self.rect.y += self.speed

    def draw(self):
        pygame.draw.rect(screen, RED, self.rect)

# Создаем игрока
player = Player(100, 100)
clock = pygame.time.Clock()
running = True

# Игровой цикл
while running:
    screen.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Перезапуск на R, если нужно (пока просто заглушка)
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                print("Restarting...")

    # Управление и отрисовка
    player.handle_keys()
    player.draw()

    pygame.display.flip()
    clock.tick(60)

pygame.quit()