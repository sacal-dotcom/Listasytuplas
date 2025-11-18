
# Ejercicios Listas y Tuplas

# Ejercicios con Listas
# 1. Lista de compras básica
#    o Crea una lista con 5 productos de supermercado y muéstrala en pantalla.

compras = ["PAN","NUTELLA","CHOCOLATE","HUEVOS","LECHE"]
print("lista: ", compras)


# 2. Modificar tu pedido
#   o Tienes una lista con 4 comidas favoritas, cambia la segunda por un nuevo platillo.

comidas = ["PAN","PIZZA","HAMBURGUESA","PAN COOK","SUSHI TEMPURA"]
comidas[0] = "AREPA"
print("nueva lista: ", comidas)

# 3. Agregar y quitar invitados
#   o Crea una lista con 3 invitados a una fiesta, agrega dos más, y luego elimina uno.

invitados=["santiago","liz","johny"]
invitados.append("andres")
invitados.append("Maria")
invitados.remove("andres")
print(invitados)

# 4. Lista inversa
#   o Crea una lista con 5 colores y muestra la lista en orden inverso usando reverse() o [::-1].

colores = ["azul","rojo","vede", "amarillo","naranja"]
colores.reverse()
print(colores)
# 5. Contando animales
#   o Crea una lista con animales y usa len() para mostrar cuántos hay.

animales = ["perro","gato","hamster","uron","pez"]
print("cantidad de animales:", len(animales))

# 6. Duplicados fuera
#   o Crea una lista con elementos repetidos y usa set() para mostrar la lista sin duplicados.

Repetidos=["1","2","2","2","3","4","4","5"]
sinduplicar = set(Repetidos)
print(sinduplicar)

# 7. Números al cuadrado
#   o Crea una lista de números y genera una nueva lista con el cuadrado de cada número usando un bucle o comprensión de listas.

numeros = [1, 2, 3, 4, 5]
cuadrados = []

for num in numeros:
    cuadrados.append(num ** 2)

print(cuadrados)


#or

numeros2 = ["1","2","3","4","5"]
cuadrados2 = [float(x)**2 for x in numeros2]
print(cuadrados2)



# 8. Lista combinada
#    o Une dos listas (por ejemplo, frutas y verduras) en una sola y muéstrala.


frutas = ["manzana","banana","pera"]
verduras = ["lechuga","tomate","zanahoria"]
combinada = frutas + verduras
print(combinada)


# 9. Eliminar por condición
#   o De una lista de números, elimina todos los que sean menores a 5.
numeros3 = [1, 6, 3, 8, 4, 10, 2]
numeros3 = [num for num in numeros3 if num >= 5]
print(numeros3)

#
numeros = [1, 3, 5, 7, 2, 9, 4]
resultado = [n for n in numeros if n >= 5]
print(resultado)

# 10. Simulación de inventario
#   o Crea una lista que represente el inventario de una tienda. Permite que el usuario agregue y quite productos mediante input().

productos = ["camisas","hoodies","cargos","zapatillas "]
#tallas = ["s","m","l", "xl","28","34","36","38","39","40"] 
escoger = str(input("ingresa el producto que deseas agregar: "))
#talla = str(input("escoge tu talla: "))
productos.append(escoger)
#productos.append(talla)
print("en tu carrito esta: ", productos)
producto_eliminado = str(input("escribe solo un producto que deseas eliminar de tu carrito: "))
productos.remove(producto_eliminado)
print("tu nuevo carrito es: ", productos)


#:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
# Ejercicios creativos con tuplas
# 1. Tupla de coordenadas 
#   o Crea una tupla que represente la ubicación (x, y) de un punto y muéstrala.
coordenadas = (5,10)
print("coordenadas del punto: ", coordenadas)
print("valor x es: ",coordenadas [0])
print("valor y es: ",coordenadas [1])

# 2. Datos de una persona
#   o Crea una tupla con nombre, edad y ciudad, y muestra cada elemento con su etiqueta.
persona = ("Santiago", 21, "Bogota")
print("Nombre: ", persona[0])
print("Edad: ", persona[1])
print("Ciudad: ", persona[2])


# 3. Desempaquetando frutas
#   o Crea una tupla con 3 frutas y asígnalas a tres variables diferentes.
Frutas = ("papaya", "sandia", "naranja")
a, b, c = Frutas 
print(b)


# 4. No se puede cambiar
#   o Intenta modificar una tupla y explica por qué da error.
Marcas = ("xiamoi", "blackberry", "huawei", "asus")
#a, b, c, d =  Marcas
#print(b)

#Marcas[1] = "Apple" 
# print(Marcas)

# las tuplas no se pueden modificar basicamente porque son inmutables, y en si uno de sus principios fundamentales radica en empaquetar e incorporar una serie de elementos o variables que no sean modificables en ningun momento como en el caso de claves o credenciales de inicio de sesion los cuales por ningun motivo pueden resultar siendo distintos. 

# 5. Concatenar tuplas
#   o Crea dos tuplas y únelas en una sola.
monedas = ("peso colombiano", "peso chileno", "sol",)
referentes = ("Euros", "dolares", "yuanes")
union = monedas + referentes 
print(union)

# 6. Tupla repetida
#   o Crea una tupla pequeña y repítela 3 veces usando el operador *.
tupla1 = ("futbol", "tennis", "baloncesto")
tupla2 = tupla1*3 
print(tupla2)

# 7. Máximo y mínimo
#   o Crea una tupla de números y encuentra el valor mayor y menor usando max() y min().
valores = (1,2,3,4,5)
x = max(valores)
y = min(valores)
print(x)
print(y)


# 8. Convertir lista a tupla
#   o Crea una lista y conviértela a tupla con tuple().
lista = ["carpeta", "esfero", "lapicero"]
tupla3 = tuple(lista)
print(tupla3)
# 9. Buscar elemento
#   o Crear una tupla y verificar si un elemento está en ella usando in.

vegetales1 = ("zanahoria", "lechuga", "espinaca")
print("lechuga" in vegetales1)

# 10. Índice de un elemento
#   o Crea una tupla y encuentra la posición de un elemento con .index().}

rapidas = ("hamburguesa", "pizza", "hot dog", "empanada")
posiciones = rapidas.index("pizza")
print("su posición es la numero: ", posiciones )