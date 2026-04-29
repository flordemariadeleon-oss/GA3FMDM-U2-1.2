#FLOR DE MARIA DE LEON MONTES
#5TO COMPUTACION A
#Pide un numero entero positivo y muestra los impares
numero = int(input("Introduce un numero entero:"))

for impar in range(1 , numero):
    if impar % 2 != 0:
        print(impar , end="-")
