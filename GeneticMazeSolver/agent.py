import pygame
import random
from config import *



class Agent:
    def __init__(self, x, y):

        self.dead = False

        #Defino la aceleracion y la velociadad en cero; empiezan en reposo
        self.acc = pygame.math.Vector2(0,0)
        self.vel = pygame.math.Vector2(0,0)
        #La posicion del agente se indica al crearse
        self.pos = pygame.math.Vector2(x,y)

        #Definimos las propiedades, posicion obteniendolas del vector posicion y el tamaño 
        self.rect = pygame.Rect(self.pos.x, self.pos.y, 10, 10)

        #Definimos los genes e iniciamos el paso en 0
        self.genes = []
        self.step = 0

        self.fitness = 0

        #Crearemos los genes
        for _ in range(TIEMPO_VIDA):

            #Usamos valores randoms para cada gen
            gen = pygame.math.Vector2(random.uniform(-.4, .4), random.uniform(-.4, .4))
            #Normalizamos el vector para que se mueva a la misma velocidad en todas direcciones
            if gen.length() > 0:
                gen.scale_to_length(.4)

            self.genes.append(gen)

    
    def calcFitness(self, metaRect):
        distancia = self.pos.distance_to(metaRect.center)


        if distancia == 0:
            distancia = 0.1

        self.fitness = 1.0 / (distancia * distancia)

    
    def update(self, obstaculos):

        if self.dead:
            return

        if self.step < len(self.genes):
            #Obtenemos Gen
            fuerza = self.genes[self.step]
            #Aplicamos gen
            self.acc += fuerza
            #Paso siguiente
            self.step += 1
        else:
            self.dead = True
            return

        self.vel += self.acc

        if self.vel.length() > 3:
            self.vel.scale_to_length(3)

        self.pos += self.vel
        self.acc *= 0

        self.rect.center = (int(self.pos.x), int(self.pos.y))

        if self.rect.collidelist(obstaculos) != -1:
            self.dead = True

    def draw(self, screen):

        if self.dead:
            pygame.draw.rect(screen, 'red', self.rect)
        else:
            pygame.draw.rect(screen, COLOR_AGENT, self.rect)

        