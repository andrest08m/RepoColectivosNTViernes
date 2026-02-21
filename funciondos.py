# crear una lista de 20 notas
import random
def crearListaNotas(cantidadNotas):
    notas=[]
    for i in range(cantidadNotas):
        notas.append(random.randint(1,5))
    return notas