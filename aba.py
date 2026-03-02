# This is a sample Python script.

# Press ⌃R to execute it or replace it with your code.
# Press Double ⇧ to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press ⌘F8 to toggle the breakpoint.

def notas():
    notas= input('Introduce las notas: ')
    notas = list(notas)
    print('Número de notas: ',len(notas))
    print('Nota más alta: ',max(notas))
    notas_numeros = [float(nota) for nota in notas]
    media = sum(notas_numeros) / len(notas_numeros)
    print('Nota mínima: ',min(notas))
    print('Nota media: ',media)
# Ejercicio 3.1
class PrismaRectangular:
    def __init__(self,altura,anchura,profundidad):
        self.altura = altura
        self.anchura = anchura
        self.profundidad = profundidad

    def calcular_volumen(self):
        volumen = self.altura*self.anchura*self.profundidad
        return volumen
    def cambiar_proporciones(self,escala):
        self.altura = self.altura * escala
        self.anchura = self.anchura * escala
        self.profundidad = self.profundidad * escala

# Ejercicio 3.2
class estudiante:
    nombre_escuela = 'EPS'
    def __init__(self,nombre,edad,cursoactual):
        self.nombre = nombre
        self.edad = edad
        self.cursoactual = cursoactual
    def mostrar(self):
        print(self.nombre,self.edad,self.cursoactual,type(self).nombre_escuela)

# Ejercicio 3.3
class producto:
    categoria_general = ''
    impuesto_global = ''
    def __init__(self,nombre,precio,stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def imprimir(self):
        for i in range(len(producto.__dict__)):
            print(producto.__dict__[i])


