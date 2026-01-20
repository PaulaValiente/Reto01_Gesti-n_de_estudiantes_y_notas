import pygame as pg
from figura_class import Figura
import random as ra

#inicializar todos los modulos de pygame, pantallas, objetos,eventos, sonidos,etc
pg.init()
x_pos=800
y_pos=600


#crear pantallas o sourceface
pantalla = pg.display.set_mode( (x_pos,y_pos) )#definicion de tamaño de pantalla
pg.display.set_caption("Intro Pygame")#agregar titulo en string a mi ventana

game_over = True

#creando mi lista de circulos para guardar los 100 objetos
lista_circulos=[]
lista_rectangulos=[]
#por cada vuelta del for voy guardando el lista un objeto figura con datos de entradas diferentes con el random.randint
for i in range(1,101):
    lista_circulos.append(Figura(ra.randint(0,800),ra.randint(0,600),color=(ra.randint(0,255), ra.randint(0,255), ra.randint(0,255)),radio=ra.randint(10,100)))
    lista_rectangulos.append( Figura(ra.randint(0,800),ra.randint(0,600),color=(ra.randint(0,255), ra.randint(0,255), ra.randint(0,255)),w=ra.randint(10,100),h=ra.randint(10,100) ))


while game_over:
    for eventos in pg.event.get(): #capturar todos los eventos mienstras se ejecuta el bucle
        #print(eventos)
        if eventos.type == pg.QUIT:
            game_over = False

    pantalla.fill( (47, 129, 138) )#asignar el color de pantalla en rgb
    #recorremos la lista de circulos cargada y llamamos a los metodos de mover y dibujar para que muestre en pantalla

    for i in range(0,100):  
        #print(i)   
        lista_circulos[i].mover(x_pos,y_pos)
        lista_rectangulos[i].mover(x_pos,y_pos)
        lista_circulos[i].dibujar_circulo(pantalla)
        lista_rectangulos[i].dibujar_rectangulo(pantalla)
    

    pg.display.flip()#funcion para recargar toda la configuracion que va en la pantalla

#cierre de pantalla
pg.quit()