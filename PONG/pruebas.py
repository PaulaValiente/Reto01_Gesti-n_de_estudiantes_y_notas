#for i in range (0,10,2):
#    print(i)
"""
from figura_class import *

objRaqueta = Raqueta(0,500)
objPelota = Pelota(400,300)

print("#########################RAQUETA")
print(objRaqueta.p_derecho)
print(objRaqueta.p_izquierdo)
print(objRaqueta.p_arriba)
print(objRaqueta.p_abajo)
print("#########################PELOTA")
print(objPelota.p_derecho)
print(objPelota.p_izquierdo)
print(objPelota.p_arriba)
print(objPelota.p_abajo)
"""
def datos_personales(*parametros):
    for datos in parametros:
        print(datos)


datos_personales("Jose","Perez",25,True,[1,2,3])        