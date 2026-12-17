import pygame

pygame.init()

screen = pygame.display.set_mode((400, 400))
screen.fill((215, 215, 215))

# Голова
pygame.draw.circle(screen, 'yellow', (200, 200), 100)
pygame.draw.circle(screen, 'black', (200, 200), 100, 1)

# Глаза
pygame.draw.circle(screen, 'red', (150, 180), 20)
pygame.draw.circle(screen, 'red', (250, 180), 15)

# Зрачки
pygame.draw.circle(screen, 'black', (150, 180), 8)
pygame.draw.circle(screen, 'black', (250, 180), 8)

# Брови
pygame.draw.line(screen, 'black', (100, 120), (180, 170), 10)
pygame.draw.line(screen, 'black', (220, 170), (300, 140), 10)

# Рот
pygame.draw.rect(screen, 'black', (150, 250, 100, 20))

pygame.display.update()

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()
