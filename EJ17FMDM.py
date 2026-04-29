#FLOR DE MARIA DE LEON MONTES
#5TO COMPUTACION A
#muestre por pantalla el número de veces que aparece la letra en la frase
import pyfiglet
titulo = pyfiglet.figlet_format("FLOR")
print(titulo)

frase = input("Introduce una frase: ")
letra = input("Introduce una letra: ")

contador = 0

for caracter in frase:
    if caracter == letra:
        contador += 1

print("La letra aparece", contador, "veces en la frase.")