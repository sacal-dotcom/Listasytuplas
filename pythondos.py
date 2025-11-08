#_____pythondos_____
#suma dos nùmeros y muestra su suma
a = float(input("Ingresa el primer número: "))
b = float(input("Ingresa el segundo número: "))
z = ("la suma entre a y b es:", a + b)
print(z)
#Calcula el área de un triángulo con base y altura ingresadas por el usuario.
base = float(input("ingresa el valor de la base: "))
altura = float(input("ingresa el calor de la altura: "))
Area = (base * altura ) / 2
print(Area)
#Calcula xyx^yxy usando el operador **.
x = float(input("Ingresa el primer número: "))
y = float(input("Ingresa el segundo número: "))
potenciado = x ** y
print(potenciado)
#Pide la edad y muestra si la persona es mayor de edad (≥18).
a = int(input("Ingresa tu edad: "))
b = 18
print(" ¿es mayor de edad?: ", a>=b)
#Pide dos cadenas y verifica si son iguales.
a = str(input("Ingresa la cadena: "))
b = str(input("ingresa la segunda cadena: "))
print(" ¿Son cadenas iguales?", a==b)
#Solicita usuario y contraseña y valida si ambos son correctos usando and.
usuario = "sancamp"
contraseña = "Dexdex20051982"
usuariocorrecto = str(input("ingresa tu usuario: "))
contraseñacorrecta = str(input("ingresa tu contraseña: "))
print(usuario == usuariocorrecto and contraseña == contraseñacorrecta )

#Pide tres valores booleanos e imprime si al menos uno es True (usa or).

a = input(" ingresa el primer valor: ")
b = input(" ingresa el segundo valor: ")
c = input(" ingresa el tercer valor: ")
print(a > b or a < b or a <= c)


#otro ejemplo 
a = input("Escribe True o False: ")
b = input("Escribe True o False: ")
c = input("Escribe True o False: ")

print(a == "True" or b == "True" or c == "True")

#Determina si un número está entre 10 y 50 y es par al mismo tiempo.

numero = int(input("Ingresa un número: "))
resultado = numero >= 10 and numero <= 50 and numero / 2 == 0
print(resultado)

#Crea una variable precio, aplica un 20% de descuento usando *= y muestra el nuevo valor.

precio = float(input("ingresa el precio en pesos: "))
precio *= 0.2
print("el valor descontado es de:", precio, "pesos")

#Pide dos números enteros y muestra el resultado de &;.
a = int(input("Primer número: "))
b = int(input("Segundo número: "))

print("Resultado:", a & b)















