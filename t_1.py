import pygame

pygame.init()

screen = pygame.display.set_mode((560, 790))

ice = (230, 230, 230)
sky = (0, 245, 245)
black = (0, 0, 0)
light = (160, 245, 220)
pink = (220, 160, 160)
fish = (175, 195, 190)

# Фон
screen.fill(sky)
pygame.draw.rect(screen, ice, (0, 438, 560, 352))
pygame.draw.line(screen, black, (0, 438), (560, 438))

# Солнце
pygame.draw.circle(screen, light, (338, 137), 183, 36)
pygame.draw.line(screen, light, (135, 134), (535, 142), 27)
pygame.draw.line(screen, light, (342, 0), (325, 315), 27)

pygame.draw.circle(screen, 'lightyellow', (338, 137), 21)
pygame.draw.circle(screen, 'lightyellow', (147, 134), 11)
pygame.draw.circle(screen, 'lightyellow', (523, 142), 11)
pygame.draw.circle(screen, 'lightyellow', (328, 312), 11)

# Функция рисования эллипса с контуром
def ellipse(color, x, y, w, h):
    pygame.draw.ellipse(screen, color, (x, y, w, h))
    pygame.draw.ellipse(screen, black, (x, y, w, h), 1)

# Голова медведя
ellipse(ice, 94, 296, 124, 66)

# Ухо
ellipse(ice, 104, 300, 20, 19)

# Глаз и нос
pygame.draw.circle(screen, black, (150, 319), 4)
pygame.draw.circle(screen, black, (217, 323), 4)

# Рот
pygame.draw.arc(screen, black, (115, 320, 100, 26),
                3.5, 6, 1)

# Туловище
ellipse(ice, 3, 344, 182, 320)

# Лунка
ellipse((75, 75, 75), 314, 550, 216, 70)
ellipse((20, 78, 64), 335, 571, 170, 49)

# Удочка
pygame.draw.lines(screen, black, False,
                  [(187, 490), (220, 424),
                   (275, 368), (355, 302),
                   (447, 236)], 3)

# Леска
pygame.draw.line(screen, black, (447, 236), (453, 588))

# Лапы медведя
ellipse(ice, 152, 415, 79, 35)
ellipse(ice, 100, 571, 134, 103)
ellipse(ice, 181, 654, 98, 35)

# Хвост рыбы
pygame.draw.polygon(screen, fish,
                    [(383, 700), (339, 705), (354, 733)])

# Плавники
pygame.draw.polygon(screen, pink,
                    [(428, 680), (393, 660), (449, 652),
                     (453, 674)])

pygame.draw.polygon(screen, pink,
                    [(405, 697), (399, 718), (424, 716)])

pygame.draw.polygon(screen, pink,
                    [(451, 692), (464, 714), (479, 697)])

# Тело рыбы
pygame.draw.ellipse(screen, fish, (380, 665, 106, 38))

# Глаз рыбы
pygame.draw.circle(screen, (120, 110, 220), (464, 678), 7)
pygame.draw.circle(screen, 'white', (462, 676), 2)

pygame.display.update()

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()
