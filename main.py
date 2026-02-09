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
# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    notas()

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
