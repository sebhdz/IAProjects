import pygame
import random
from agent import Agent
from config import *

pygame.init()

pygame.display.set_caption("MAZE")
screen = pygame.display.set_mode((WIDTH, HEIGHT))

clock = pygame.time.Clock()

running = True

agentes = []

def initAgents():
    global agentes
    agentes = [Agent(100, 50) for _ in range(CANTIDAD_AGENTES)]    

obstaculos = [

    #Rectangulo principal
    pygame.Rect(0, 0, 1280, 20), 
    pygame.Rect(0, 700, 1280, 20), 
    pygame.Rect(0, 0, 20, 720), 
    pygame.Rect(1260, 0, 20, 720),
    
    pygame.Rect(200, 0, 20, 250),
    pygame.Rect(200, 370, 20, 350),

    pygame.Rect(200, 370, 300, 20),
    pygame.Rect(480, 120, 20, 250),

    pygame.Rect(630, 0, 20, 550),
    pygame.Rect(630, 530, 200, 20),

    pygame.Rect(850, 200, 20, 150),
    pygame.Rect(850, 350, 250, 20)
]

goal = pygame.Rect(1200, 40, 40, 40)

initAgents()

def cross(parentA, parentB):

    child = Agent(100, 50)

    puntoDeCorte = random.randint(0, len(parentA.genes))

    dnaA = parentA.genes[:puntoDeCorte]
    dnaB = parentB.genes[puntoDeCorte:]

    dnaChild = dnaA + dnaB

    child.genes = dnaChild

    return child


def createNewGeneration():

    global agentes

    newGeneration = []

    fitnessList = [dummy.fitness for dummy in agentes]

    bestIdx = fitnessList.index(max(fitnessList))

    for _ in range(CANTIDAD_AGENTES):

        parents = random.choices(agentes, weights=fitnessList, k=2)
        parentA = parents[0]
        parentB = parents[1]

        child = cross(parentA, parentB)
        newGeneration.append(child)
    
    agentes = newGeneration


while running:
    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                initAgents()

        if event.type == pygame.QUIT:
            running = False


    screen.fill(BACKGROUND)

    for pared in obstaculos:
        pygame.draw.rect(screen, COLOR_WALLS, pared)

    pygame.draw.rect(screen, 'green', goal)
    
    allDead = True
    
    for dummy in agentes:
        dummy.draw(screen)
        dummy.update(obstaculos)
        if not dummy.dead :
            allDead = False

    if allDead:
        for dummy in agentes:
            dummy.calcFitness(goal)
        createNewGeneration()
    
    pygame.display.flip()

pygame.quit()
