# 1. A partir del ingreso de una edad, si coincide con el valor 18, mostrar el mensaje “Usted tiene 18 años”. 
numero = int(input("Ingrese un numero: "))
if numero == 18:
    print("Usted tiene 18 años")
else: 
    print("usted ingreso un numero distinto a 18")

# 2. A partir del ingreso de una edad, determinar si la persona es mayor de edad. Si es mayor o igual que 18 se mostrará el mensaje “UD ES MAYOR DE EDAD”. 
edad = int(input("Ingrese su edad: "))
if edad >= 18:
    print("UD ES MAYOR DE EDAD")


# 3. A partir del ingreso de una edad, determinar si la persona es mayor de edad o no. 
# Si es mayor de 18 se mostrará el mensaje “UD ES MAYOR DE EDAD” caso contrario “UD ES MENOR DE EDAD”. 
edad = int(input("Ingrese su edad: "))
if edad >= 18:
    print("UD ES MAYOR DE EDAD")
else:
    print("UD ES MENOR DE EDAD")

# 4. A partir del ingreso de la altura de un basquetbolista determinar si es pivot o no. Para serlo el mismo deberá medir más de 1.80 metros. 
altura = float(input("Ingrese su altura: "))
if altura >= 1.80:
    print("Usted puede ser pivot")
else:
    print("No puede ser pivot, se necesita al menos medir mas de 1.80 metros")


# 5.Pedirle al usuario su edad, determinar si el usuario es adolescente (edad entre 13 y 17 inclusive) 
# + 6. Pedirle al usuario su edad, determinar si el usuario NO es adolescente. 
edad = int(input("Ingrese su edad: "))
if edad >= 13 and edad < 17:
    print("El usuario es adolescente")
else:
    print("El usuario NO es adolescente")

# 7. Pedirle al usuario su edad, determinar si es mayor (18 años o más), niño/a (menor de 10), 
# pre-adolescente (edad entre 10 y 13 años inclusive) o adolescente (edad entre 13 y 17 años). 
edad = int(input("Ingrese su edad: "))
if edad >= 18:
    print("es mayor")
elif edad <= 17 and edad > 13:
    print("es adolecente")
elif edad <= 13 and edad >= 10:
    print("pre-adolecente")
else:
    print("es menor de edad")

# 8. A partir del ingreso de la altura en centímetros de un jugador de baloncesto, el programa deberá determinar la posición
# del jugador en la cancha, considerando los siguientes parámetros: 
# Menos de 160 cm: Base 
# Entre 160 cm y 179 cm: Escolta 
# Entre 180 cm y 199 cm: Alero 
# 200 cm o más: Ala-Pívot o Pívot 

edad = float(input("Ingrese su altura (cm): "))
if edad >= 200:
    print("Posición del jugador: Ala-Pívot o Pívot")
elif edad <= 199 and edad > 180:
    print("Posición del jugador: Alero")
elif edad <= 179 and edad >= 160:
    print("Posición del jugador: Escolta")
else:
    print("Posición del jugador: Base")

# 9.Los argentinos nativos y por opción desde los dieciséis (16) años y 
# los argentinos naturalizados desde los dieciocho (18) años están habilitados a votar. 
# A partir del ingreso de la edad del usuario y el estado (si es naturalizado o nativo), 
# se deberá informar si es o no posible que la persona concurra a votar en base a la información suministrada.

edad = int(input("Porfavor ingrese su edad: "))
estado = input("Porfavor ingrese su estado (nativo/naturalizado): ")

if edad >= 16 and estado == "nativo":
    print("Usted puede votar")
elif edad >= 18 and estado == "naturalizado":
    print("Usted puede votar")
else:
    print("Usted NO puede votar")

# 10. Ingresar el sueldo, estado civil (casado o soltero) y cantidad de hijos de un empleado. 
# Determinar si el empleado debe o no pagar el impuesto a las ganancias. 
# El mismo no se pagará si el empleado es casado con hijos y sus ingresos son menores a $2.200.000.

sueldo = float(input("Ingresar sueldo: "))
estado_civil = input("Estado civil (soltaro/casado): ")
hijos = int(input("Ingrese la cantidad de hijos que tiene (1,2,3...): "))

if estado_civil == "casado" and hijos > 0 and sueldo < 2200000:
    print("Usted NO debe pagar el impuesto a las ganancias")
else:
    print("Usted debe pagar el sueldo a las ganancias")

# 11. Mostrar un número aleatorio entre el 1 y el 10 inclusive. 
numero = int(input("Ingrese un numero: "))

if numero == 1:
    print(9)
elif numero == 2:
    print(8)
elif numero == 3:
    print(7)
elif numero == 4:
    print(4)
elif numero == 5:
    print(5)
elif numero == 6:
    print(6)
elif numero == 7:
    print(3)
elif numero == 8:
    print(2)
elif numero == 9:
    print(10)
elif numero == 10:
    print(1)

# 12. nota = random.randint(1, 10)

nota = 8

if nota >= 6:
    print(f"Promoción directa, la nota es {nota}")
elif nota >= 4:
    print(f"Aprobado, la nota es {nota}")
else:
    print(f"Desaprobado, la nota es {nota}")