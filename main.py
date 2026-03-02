if __name__ == '__main__':
    from coche import Coche
    from Cochelectrico import CocheElectrico
    from Cochecombustion import CocheCombustion
    coche1 = CocheElectrico('Toyota','122ABF')
    coche1.repostar(100)
    coche1.avanzar(50)
    print(coche1.gasolina)

    coche2 = CocheCombustion('Mercedes','meow')
    coche2.repostar(100)
    coche2.avanzar(50)
    print(coche2.gasolina)