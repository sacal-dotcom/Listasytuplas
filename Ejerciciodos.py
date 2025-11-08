# 1. Contar cuántos caracteres tiene la frase (incluyendo espacios)
frase = "Holamundo"
print(len(frase))

# 2. Convertir el nombre a mayúsculas
nombre = "juan perez"
print(nombre.upper())
# 3. Contar cuántas veces aparece la letra "a" en el texto
texto = "La casa está vacía"
contador = texto.lower().count('a')
contador_dos = texto.lower().count('á')
print(contador+contador_dos)

# 4. Mostrar la palabra repetida 5 veces, separada por espacios
palabra = "Python"
x = (palabra * 5)
print(x. replace ("n",  "n "))

# 5. Mostrar la última letra de la cadena
mensaje = "Programación"
ultima_letra = mensaje[-1]
print(ultima_letra)         

# 6. Mostrar la cadena al revés
cadena = "Hola Mundo"
cadena_inversa = cadena[::-1]
print(cadena_inversa)

# 7. Reemplazar "Java" por "Python" en la frase
frase = "Me gusta Java"
frase2 = frase. replace("Java","python")
print(frase2)

# 8. Mostrar solo los primeros 4 caracteres del título
titulo = "Introducción"
x = titulo [0:4]
print(x)

# 9. Contar cuántas palabras tiene la oración (separadas por espacios)
oracion = "Python es divertido"
cantidad_palabras = (len(oracion.split()))
print(cantidad_palabras)

oracion = "Python es divertido"
palabras = oracion
print(palabras)

# 10. Convertir la cadena a formato título → "El Señor De Los Anillos"
libro = "el señor de los anillos"
titulo = (libro.title())
print(titulo)

# 11. Quitar los espacios en blanco al inicio y al final del saludo
saludo = "   Hola mundo   "
saludo_limpio = saludo.replace(" ", "")
saluco_correcto = saludo_limpio.replace("a", "a ")
print(saluco_correcto)

# 12. Verificar si la cadena contiene solo letras (sin números ni símbolos)
codigo = "Python3"
solo_letras = codigo.isalpha()

print(solo_letras)

# 13. Mostrar las iniciales del nombre completo → "C.A.G."
nombre_completo = "Carlos Alberto García"
iniciales = nombre_completo[0]+nombre_completo[7]+nombre_completo[15]
correcto = iniciales.replace("",  ".")
print(correcto)

# 14. Reemplazar las vocales con "_" (guion bajo)
frase = "Estoy aprendiendo Python"
vocales = "aeiouAEIOU"
resultado = ""

for letra in frase:
     if letra in vocales:
        resultado += "_"
     else:
        resultado += letra
print(resultado)  

#OTRA SOLUCIÓN 

for vocal in "aeiouAEIOU":
    frase = frase.replace(vocal, "_")

print(frase)
        

# 15. Crear un nombre de usuario con las 2 primeras letras del nombre + 3 últimas del apellido, en minúsculas
nombre = "santiago"
apellido = "campos" 
usuario = nombre[0:2]+apellido[3:6]
print(usuario)#XD 

for letra in "no se":
    print(letra)

hola1 = 8
hola1 = 6
print(hola1)

precio = float(input("ingresa el precio en pesos: "))
precio *= 0.2
print("el valor descontado es de:", precio, "pesos")








