#FLOR DE MARIA DE LEON MONTES
#5TO COMPUTACION A
#Pregunta al usuario su edad y los años que ha cumplido
edad = int(input("Por favor ingrese su edad: "))

for edad in range(-1):
    print("-" ,edad)
for a in range(1, edad + 1):
    literal = f"Has cumplido {a} año"
    if a == 1:
       print(literal)
    else:
        print(literal + 's')
