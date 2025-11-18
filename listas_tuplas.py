#LISTAS EN PYTHON
#LAS LISTAS QUE TINEN COMO CARACTERISTICAS SER MUTABLES
#LAS LISTAS SON ORDENADAS
#LAS LISTAS SE DEFINAN CON LLAVES
#Ejemplo 
estudiante = ["ERIK","ZULETA","ANGIE","CAROL","LEONARDO"]
print(estudiante)#imprimir la lista 
print(len(estudiante))#imprimimos la cantidad de datos de la lista 
print(estudiante[4])#imprimir la posición solicitada de la lista
estudiante[2] = "LORENOTA" #MODFIFICAR O MUTAR UNA LISTA (cambiar variable)
print(estudiante)#imprime la nueva lista con las nuevas variables
estudiante.append("SANTIAGO")#append sirve para agregar un objeto, elemnto o variable a la lista de variables
print(estudiante)
estudiante.remove("ERIK")#remove sirve para remover variables o elementos de la lista de variables
print(estudiante)
estudiante.remove(estudiante[3])
print(estudiante)
del estudiante[0]#del sirve para eliminar 
print(estudiante)
for estudiante in estudiante:#para recorrer la lista en ciclos
     print(" ",estudiante)
#======================================
#====================TUPLAS============
#======================================
#======================================
#lAS TUPLAS SON ORDENADAS 
#LAS TUPLAS NO SON MUTABLES 
#LAS TUPLAS SE DEFINEN CON PARENTESIS ()
equipos = ("nacional", "millonarios", "santa fe", "junior","america","tolima")
print(equipos)
print("el equipo es: ", equipos[3])#muestra la posición
#NO SE PUEDEN AGREGAR VARIABLES A LA TUPLA

for equipo in equipos:#recorrer la tupla con un ciclo for
    print("equipo: ", equipo)             
#NO SE PUEDEN MODIFICAR LAS VARIABLES DE LA TUPLA

           




















