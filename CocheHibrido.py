from Cochecombustion import CocheCombustion
from Cochelectrico import CocheElectrico

class CocheHibrido(CocheCombustion,CocheElectrico):
    def __init__(self, marca, matricula):
        super().__init__(marca, matricula)
