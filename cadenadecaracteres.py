#la cadena de caracteres se refiere a una serie de datos que ocupa un espacio
#ejemplo: A,1?;Jm = JUNTOS FORMAN CADENAS DE CARACTERES
# ::::::::::::::::::::::::::::::::::::::::::::::::
print("hola, Mundo") 
curso = "programacion uno"
#
print("su curso es:", curso )
#
institucion = "sena"#variable tipo texto
print("su curso es:",curso,"su institucion es:",institucion)
trimestre = 1 #variable tipo numero
#imprimir varias variables
print("su trimestre es", trimestre)
print(len(institucion))#el comando len sirve para contar la cantidad de caracteres de la variable declarada
print(len(curso))
#::::::::::::::::::::::::::::::::::::::::::::::::::
print(curso.upper())#comando upper sirve para pasar la cadena de texto en mayuscula
print(curso.lower())#comando lower sirve para pasar la cadena de texto en minuscula
#::::::::::::::::::::::::::::::::::::::::::::::::::
print(institucion[0])#los corchetes sirven para traer la posicion del caracter
print(institucion[1])
print(institucion[2])
print(institucion[3])
#::::::::::::::::::::::::::::::::::::::::::::::::::
print(institucion[0:2])#los corchetes y los dos puntos traen un rango de la cadena de texto 
print(institucion[0:3])
#CONCATENAR
print((institucion + " " +curso).upper())
#COMPARAR VARIABLES
print(curso == institucion) #fALSO
print(institucion == institucion) #VERDADERO
print("analisis y desarrollo de sistemas". replace ("sistemas", "software")) #remplazar caracteres en la cadena de texto
#crear correo, incial nombreS,  apellido, incical 2do apellido 
nombre="santiago"
apellido_uno="campos"
apellido_dos="Alvarado"
correo="@sena.edu.com"
c = nombre[0]+apellido_uno[0:6]+apellido_dos[0]+correo

print(c)
