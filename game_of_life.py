#Juego de la vida de Conway
#Importando librerías y módulos necesarios
import pygame
import sys 


pygame.init() #Inicializando pygame

#Definiendo el tamaño de la pantalla de juego
width, height= 720, 720
screen= pygame.display.set_mode((width, height))

#Definiendo el número de bloques horizontales y verticales 
verblocks=60
horblocks=60
#Definiendo la altura y la anchura de los bloques
blockw=width//horblocks
blockh=height//verblocks
#Creando matrices
celulas=[] #Matriz base
celulas2=[] #Matriz secundaria, a la que se copiarán los contenidos de la matriz base
for i in range (horblocks):
    celulas.append([])
    celulas2.append([])
    for j in range(verblocks):
        celulas[i].append(0)
        celulas2[i].append(0)

#Creando variables con los colores
negro=(0,0,0)
verde=(0,255,0)
gris=(100,100,100)

#Definiendo el framerate del juego
FPS=10
clock=pygame.time.Clock() #Inicializando variable del reloj

#Llenando la pantalla de un color 
screen.fill(gris)
#Poniendo nombre a la ventana
pygame.display.set_caption("Conway's Game of Life")


simulando=False
 


while True:
    #Eventos de pygame
    for event in pygame.event.get():
        if event.type == pygame.QUIT:#Salir del juego
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:#Presionar espacio para iniciar o parar simulación
                simulando= not simulando
        if not simulando:
            if event.type == pygame.MOUSEBUTTONUP: #Hacer click sobre un bloque para cambiar su valor en la matriz asociada
                mousex,mousey= pygame.mouse.get_pos()
                row=int(mousex//blockw)
                col=int(mousey//blockh)
                if celulas[row][col]==0:
                    celulas[row][col]=1 #1= célula viva
                else:
                    celulas[row][col]=0 #2= célula muerta
 
    for i in range(horblocks):
        for j in range(verblocks):
            rect=pygame.Rect(i*blockw,j*blockh,blockw-1,blockh-1) 
            if celulas[i][j]==0:
                pygame.draw.rect(screen,negro,rect) #Si en la matriz asociada un bloque tiene valor 0, dibujar bloque negro
            else:
                pygame.draw.rect(screen,verde,rect)#De lo contrario, dibujar bloque verde

#Reglas del Game of Life mientras la simulación está activa
    if simulando: 
        for i in range(horblocks):
            for j in range(verblocks):
                #Ubicación de células vecinas
                izq=(i-1)%horblocks #Operador módulo utilizado para que la cuadrícula se comporte cíclicamente
                der=(i+1)%horblocks
                ar=(j-1)%verblocks
                ab=(j+1)%verblocks
                vecinos=0
                #Contando vecinas
                if celulas[izq][ar]==1:
                    vecinos+=1
                if celulas[i][ar]==1:
                    vecinos+=1
                if celulas[der][ar]==1:
                    vecinos+=1
                if celulas[izq][j]==1:
                    vecinos+=1
                if celulas[der][j]==1:
                    vecinos +=1
                if celulas[izq][ab]==1:
                    vecinos +=1
                if celulas[i][ab]==1:
                    vecinos+=1
                if celulas[der][ab]==1:
                    vecinos+=1
                #Aplicando las reglas del juego
                if celulas[i][j] == 1:  #Si está viva
                    if vecinos < 2 or vecinos > 3:
                        celulas2[i][j] = 0  #Muere
                    else:
                        celulas2[i][j] = 1  #Sobrevive
                else:  #Si está muerta
                    if vecinos == 3:
                        celulas2[i][j] = 1  #Revive
                    else:
                        celulas2[i][j] = 0 #Permanece muerta
            
        celulas=[]
        for row in celulas2: #Copiando los contenidos de la matriz base a la matriz secundaria
            celulas.append(row[:])
    clock.tick(FPS) #Aplicando framerate
    pygame.display.update() #Actualizando la pantalla


  