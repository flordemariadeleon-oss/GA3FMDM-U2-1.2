#FLOR DE MARIA DE LEON MONTES
#5TO COMPUTACION A
#Le indicara el insteres anual y el numero de años
cantidad = float(input("¿Cantidad a invertir? "))
interes = float(input("¿Interés porcentual anual? "))
años = int(input("¿Años? "))
for i in range(1):
    cantidad *= 1 + interes / 100
    print("Capital tras 1 año: " + str(cantidad))
for i in range(1, años):
    cantidad *= 1 + interes / 100
    print("Capital tras " + str(i+1) + " años: " + str(cantidad))



