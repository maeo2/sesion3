class Coche:
    km_por_marca = {}
    def __init__(self, marca, matricula):
        self.marca = marca
        self.matricula = matricula
        self.gasolina = 0
        self.km_recorridos = 0
        self.consumo = 0.05
        if marca not in Coche.km_por_marca:
            Coche.km_por_marca[marca] = 0


    def avanzar(self,km):
        consumo = self.consumo * km
        if consumo > self.gasolina:
            print("El coche no tiene gasolina suficiente")
        else:
            self.km_recorridos += km
            self.gasolina -= consumo
            Coche.km_por_marca[self.marca] += km
            print(f"El coche ha avanzado {km} km")
    def repostar(self, litros):
        self.gasolina += litros

    def devolver(self, marca):
        if marca in Coche.km_por_marca:
            return Coche.km_por_marca[marca]
        else:
            return 0
    def __str__(self):
        return (f"Marca del coche: {self.marca}\n"
              f"Matricula del coche: {self.matricula}\n"
                f"Gasolina del coche: {self.gasolina}")