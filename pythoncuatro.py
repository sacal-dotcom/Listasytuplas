#Tienes una lista con el orden de canciones de una playlist.
#Escribe un programa que pida al usuario un número n y rote la lista de canciones n posiciones a la
#derecha.
playlist =("trap", "lil peep", "xxtentation", "suicideboys", "House")
n = int(input("ingresa la cantidad de posiciones que deseas rotar a la derecha: ")) 
n = n % len(playlist)
playlist2 = playlist[-n:] + playlist[:-n]
print(playlist2)
# 2. Filtrar Ingredientes Prohibidos
# Un chef tiene una lista de ingredientes para una receta.
# Escribe un programa que pida al usuario los ingredientes que no quiere (pueden ser varios, separados
# por coma) y genere una nueva lista eliminando los ingredientes prohibidos.
# python
# CopiarEditar
# # Ejemplo
# ingredientes = ["harina", "huevo", "leche", "azúcar", "chocolate"]
# # Prohibidos: huevo, leche -+ ["harina", "azúcar", "chocolate"]

ingredientes = ["harina", "huevo", "leche", "azúcar", "chocolate"]
prohibidos = str(input("escribe tu restricciones(separalas por comas): "))
resultado = []   # lista vacía

for ing in ingredientes:
    if ing not in prohibidos:
        resultado.append(ing)

print(resultado)











