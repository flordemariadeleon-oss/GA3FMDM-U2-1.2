#FLOR DE MARIA DE LEON MONTES
#5TO COMPUTACION A
#Pide un numero entero positivo y muestra su cuenta atras
numero = int(input("Ingrese un numero para la cuenta regresiva:  "))
for numero in range( numero, -1, -1):
   print("El numero es: ", numero)
   numero = -1
