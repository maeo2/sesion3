from abc import ABC, abstractmethod
class Coche(ABC):
    km_por_marca = {}
    def __init__(self, marca, matricula):
        self.__marca = marca
        self.__matricula = matricula
        self.gasolina = 0
        self.km_recorridos = 0
        self.consumo = 0.05
        if marca not in Coche.km_por_marca:
            Coche.km_por_marca[marca] = 0

    @property
    def marca(self):
        return self.__marca
    @property
    def matricula(self):
        return self.__matricula

    @abstractmethod
    def avanzar(self,km):
        pass
        # consumo = self.consumo * km
        # if consumo > self.gasolina:
        #     print("El coche no tiene gasolina suficiente")
        # else:
        #     self.km_recorridos += km
        #     self.gasolina -= consumo
        #     Coche.km_por_marca[self.marca] += km
        #     print(f"El coche ha avanzado {km} km")
    @abstractmethod
    def repostar(self, litros):
        pass
        #self.gasolina += litros
    @abstractmethod
    def devolver(self, marca):
        pass
        # if marca in Coche.km_por_marca:
        #     return Coche.km_por_marca[marca]
        # else:
        #     return 0
    def __str__(self):
        return (f"Marca del coche: {self.__marca}\n"
              f"Matricula del coche: {self.matricula}\n"
                f"Gasolina del coche: {self.gasolina}")