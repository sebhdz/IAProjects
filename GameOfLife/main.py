import pygame
import random

pygame.init()

anchoVentana = 800
largoVentana = 800

pygame.display.set_caption("GAME OF LIFE - CONWAY")
ventana = pygame.display.set_mode((anchoVentana,largoVentana))
reloj = pygame.time.Clock()
corriendo = True


def crearMapa():
    probabilidad = .15
    return [[( random.random() < probabilidad) for x in range (anchoVentana)] for y in range(largoCelulas)]

anchoCelulas = 40
largoCelulas = 40
celulas = crearMapa()


def contarVecinosVivos(x, y):
    contador = 0
    for ky in range(-1, 2):

        if ((y + ky) < 0) or (((y + ky) >= largoCelulas)): 
            continue

        for kx in range(-1, 2):

            if (x + kx) < 0 or (((x + kx) >= anchoCelulas)):
                continue 
            if (kx == 0) and (ky == 0):
                continue

            contador = (contador+1) if celulas[x+kx][y+ky] else contador

    return contador


def actulizarMapa():

    nuevas_celulas = [[False for x in range(anchoCelulas)] for y in range(largoCelulas)]

    for y in range(largoCelulas):
        for x in range(anchoCelulas):

            estaViva = celulas[x][y]
            vecinos = contarVecinosVivos(x, y)

            if estaViva:
                if (1 < vecinos < 4):
                    nuevas_celulas[x][y] = True

            else:
                if vecinos == 3:
                    nuevas_celulas[x][y] = True
    
    return nuevas_celulas        


while corriendo:
    for evento in pygame.event.get():
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_r:
                celulas = crearMapa()
        if evento.type == pygame.QUIT:
            corriendo = False

    ventana.fill((46,46,46))

    for y in range(anchoCelulas):
        for x in range(largoCelulas):
            color = 'white ' if celulas[x][y] else 'black'

            pygame.draw.rect(ventana, color, (( (x*20)+1), ((y*20)+1), 18, 18))

    celulas = actulizarMapa()
    pygame.display.flip()

    reloj.tick(6)


pygame.quit()


