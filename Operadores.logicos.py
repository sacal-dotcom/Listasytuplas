#Operadores en python 
print("========OPERADORES ARITMETICOS========")
a = 10
b = 5
print ( f"la suma de a + b es igual:" ,a + b)
print ( f"la resta de a menos b es igual:" , a - b)
print ( f"la multiplicacion de a por b es igual:" , a * b)
print ( f"la divisiòn de a sobrer b es igual:" , a/b) 
#
print("==============OPERADORES RELACIONALES=======")
print("a == b", a==b)#el dimbolo (==) es para comparar relaciones identicas
print(" a != b", a!=b)# signo de admiracion mas igual significa diferente o es la relacion diferente.
print("a < b",a < b  )#Relacion menor que 
print(" a > b" ,a > b)#Relacion mayor que 
print(" a <=b", a<=b)#Relaciones menores o iguales
print(" a >=b", a>=b)#Relacione mayores o iguales 
#
print("===========OPERADORES LOGICOS======") 
x = True
y = False
#AND
print("x AND y", x and y)
print("x OR y", x or y)
print("x O y",  x is not y)
print("========OPERADORES UANIRIOS=====")
z = 7
print ("z es positivo", {+z})# para designar valores posistivos
print ("z es negativo", {-z})# para designar valores negativos
print ("not (z > 0)", {not(z > 0)})

#1. Declaración simple: Crea tres variables (nombre, edad, altura) y asígnales valores adecuados.
#Imprime sus valores.
nombre = "santiago"
edad = 20
altura = 174
print(nombre)
print (edad)
print (altura) 

print (f"nombre: {nombre}, edad: {edad}, altura: {altura}")


#2. Identificar tipo: Declara variables de tipo entero, flotante, cadena y booleano. Usa type() para
#mostrar su tipo.

x = 5
y = 2.5
z = "python es cool"
booleano = False
print(type(x))
print(type(y))
print(type(z))
print(type(booleano))


#3. Concatenación: Declara dos variables de texto con tu nombre y apellido. Combínalas en una
#sola variable e imprímela.

nombre = "Santiago"
apellido = "Campos"
Ejemplo = (nombre + " " + apellido)
print(Ejemplo)


#4. Operaciones numéricas: Declara dos variables numéricas y muestra la suma, resta,
#multiplicación y división.

x = 50
y = 50

print( f" la suma de x mas y es igual a:", x + y)
print( f"la resta de x menos y es igual a:", x - y)
print ( f"la multiplicación de x por y es igual a:", x * y) 
print ( f"la division de x sobre y es igual a:",x/y)


#5. Booleanos: Crea dos variables booleanas y usa operadores

Es_estudiante = True
pero_del_sena = True

print(Es_estudiante and pero_del_sena)
print(Es_estudiante or pero_del_sena)
print(not Es_estudiante )










