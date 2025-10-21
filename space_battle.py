import random
import sys

import pygame

pygame.init()

a, s = 700, 1000
oyna = pygame.display.set_mode((a, s))
pygame.display.set_caption("Fazoviy jang")

rasm = pygame.image.load("fazo.jpg").convert()
rasm = pygame.transform.scale(rasm, (a, s))

kema = pygame.image.load("kema_03.jpg").convert()
kema.set_colorkey((0, 0, 0))
kema = pygame.transform.scale(kema, (120, 120))
kema_eni, kema_boyi = kema.get_size()
kema_x = (a - kema_eni) // 2
kema_y = s - kema_boyi - 20

# --- O'q ro'yxati ---
oqlar = []
dushmanlar = []

rasm_y1 = 0
rasm_y2 = -s
scroll_speed = 1.2
fps = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24)
old_fps = 120

YANGI_DUSHMANLAR = pygame.USEREVENT + 1
pygame.time.set_timer(YANGI_DUSHMANLAR, 1000)

while True:
    for n in pygame.event.get():
        if n.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # 🔫 O'q chiqarish (Shift bosilganda)
        if n.type == pygame.KEYDOWN:
            if n.key == pygame.K_l:
                oqlar.append([kema_x + kema_eni // 2 - 5, kema_y])  # markazdan chiqadi

    tugmalar = pygame.key.get_pressed()

    if (tugmalar[pygame.K_a] or tugmalar[pygame.K_LEFT]) and kema_x > 0:
        kema_x -= 10
    if (tugmalar[pygame.K_d] or tugmalar[pygame.K_RIGHT]) and kema_x < a - 120:
        kema_x += 10
    if (tugmalar[pygame.K_w] or tugmalar[pygame.K_UP]) and kema_y > 0:
        kema_y -= 10
    if (tugmalar[pygame.K_s] or tugmalar[pygame.K_DOWN]) and kema_y < s - 100:
        kema_y += 10

    if n.type == YANGI_DUSHMANLAR:
        x = random.randint(0, a - 50)
        y = -50
        dushmanlar.append([x, y])
        pygame.time.set_timer(YANGI_DUSHMANLAR, random.randint(400, 1400))

    # Fonni aylantirish
    rasm_y1 += scroll_speed
    rasm_y2 += scroll_speed
    if rasm_y1 >= s:
        rasm_y1 = -s
    if rasm_y2 >= s:
        rasm_y2 = -s
    oyna.blit(rasm, (0, rasm_y1))
    oyna.blit(rasm, (0, rasm_y2))

    # 🚀 O'qlarni chizish va yuqoriga harakatlantirish
    for o_q in oqlar[:]:
        o_q[1] -= 15  # tezlik
        pygame.draw.rect(oyna, (255, 255, 0), (o_q[0], o_q[1], 10, 20))
        if o_q[1] < -20:  # ekran yuqorisidan chiqib ketsa
            oqlar.remove(o_q)

    for o_q in oqlar[:]:
        for dushman in dushmanlar[:]:
            masofa = ((o_q[0] - dushman[0]) ** 2 + (o_q[1] - dushman[1]) ** 2) ** 0.5
            if masofa < 30:
                dushmanlar.remove(dushman)
                oqlar.remove(o_q)

    # Kemani chizish
    oyna.blit(kema, (kema_x, kema_y))
    fps.tick(60)
    pygame.display.update()
