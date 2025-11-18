# ----------------------------------------------
# DICCIONARIOS Y SETS EN PYTHON - EXPLICACIÓN
# ----------------------------------------------

# DICCIONARIO:
# Un diccionario en Python es una colección no ordenada de elementos que se almacenan como pares clave-valor.
# Cada clave dentro del diccionario debe ser única, y se accede al valor a través de su clave.
# Los diccionarios se definen usando llaves {}, por ejemplo:
# persona = {"nombre": "Ana", "edad": 25}
# Son mutables (se pueden modificar), y muy útiles para representar objetos, registros, etc.

persona = {
    "id" : 1,
            "nombre": "santi",
    "edad" : 20,
    "profesion": "estudiante",
     }
print("diccionario: ", persona) 

print("nombre de la persona: ", persona["nombre"])

#
# Creamos un diccionario que representa información de una persona
persona = {
    "nombre": "Carlos",          # Clave "nombre" con valor "Carlos"
    "edad": 30,                  # Clave "edad" con valor 30
    "profesion": "Ingeniero"    # Clave "profesion" con valor "Ingeniero"
}

# Imprimimos el diccionario completo
print("Diccionario completo:", persona)

# # Accedemos al valor de una clave específica
print("Nombre de la persona:", persona["edad"])  # Mostrará "Carlos"

# Modificamos el valor asociado a una clave
persona["edad"] = 25
print("Edad actualizada:", persona["edad"])  # Mostrará 25

# Agregamos una nueva clave-valor al diccionario
persona["ciudad"] = "Bogotá"
print("Diccionario con nueva clave:", persona)
#recorrer un diccionario con un ciclo for
for clave, valor in persona.items():
    print("f:clave:{clave}, -> valor:{valor}")











