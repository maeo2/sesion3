from coche import Coche
class CocheElectrico(Coche):
    def __init__(self, marca, matricula):
        super().__init__(marca, matricula)
        self.consumo = 0.02

    def avanzar(self,km):
        consumo = self.consumo * km
        if consumo > self.gasolina:
            print("El coche no tiene gasolina suficiente")
        else:
            self.km_recorridos += km
            self.gasolina -= consumo
            Coche.km_por_marca[self.marca] += km
            print(f"El coche ha avanzado {km} km")