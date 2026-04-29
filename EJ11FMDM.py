#FLOR DE MARIA DE LEON MONTES
#5TO COMPUTACION A
#Pide un numero entero y muestra un triangulo

numero = int(input("Ingresa un numero entero: "))

asterisco = "*"
for i in range(1, numero + 1):
    print(f"{asterisco}")
    asterisco = asterisco + "*"