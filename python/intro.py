import datetime
import re
import os

#Comentarios de una sola linea
"""
  Comentarios de
  multiples lineas
"""
#Creacion de variables
nombre = "Juan"
#Tipos de datos 
var_string = "Hola"
var_int = 10
var_float = 3.14
var_bool = True
var_list = [1, 2, 3]
var_dict = {"clave": "valor"}
var_tuple = (1, 2, 3)
var_undefined = None
var_range = range(5) # imprime 0, 1, 2, 3, 4

#En python no se pueden juntar strings mas numeros, para eso se debe convertir el numero a string
var_string_numero = "El numero es: " + str(var_int)

#imprimir valores
print(var_list[1]) #imprime el segundo elemento de la lista
print(var_dict["clave"]) #imprime el valor de la clave "clave" del diccionario
print(var_tuple[2]) #imprime el tercer elemento de la tupla

#Condicionales
if var_int > 5:
    print("El numero es mayor que 5")
elif var_int == 5:
    print("El numero es igual a 5")
else:
    print("El numero es menor que 5")

#operadores logicos
"""
  AND
  OR
  NOT
"""
#operadores aritmeticos
"""
  + Suma
  - Resta 
  * Multiplicacion
  / Division
  // Division entera
  % Modulo
  ** Potencia
"""
#operadores de asignacion
"""
  = Asignacion
  += Suma y asigna
  -= Resta y asigna
  *= Multiplica y asigna
  /= Divide y asigna
  //= Divide entera y asigna
  %= Modulo y asigna
  **= Potencia y asigna
"""
#operadores de comparacion
"""
  == Igual a
  != Distinto a
  > Mayor que
  < Menor que
  >= Mayor o igual que
  <= Menor o igual que
"""
#Match
match var_int:
    case 1:
        print("El numero es 1")
    case 2:
        print("El numero es 2")
    case 3:
        print("El numero es 3")
    case _:
        print("El numero no es 1, 2 o 3")

#ciclos
#ciclo while
while var_int > 0:
    print(var_int)
    var_int -= 1

#ciclo for
for i in range(5):
    print(i)

#recorrer una lista
for item in var_list:
    print(item)

#funciones
def mi_funcion(parametro1, parametro2):
    return parametro1 + parametro2

#try except
try:
    resultado = mi_funcion(10, 5)
    print(resultado)
except Exception as e:
    print("Ocurrio un error: ", e)

#Fechas en python
fecha_actual = datetime.datetime.now()
print("Fecha y hora actual: ", fecha_actual)

#expresiones regulares en python
txt = "Mi numero de telefono es 123-456-7890"
#Buscar un patron de numeros de telefono
x = re.search(r"\d{3}-\d{3}-\d{4}", txt)
if x:
    print("Se encontro un numero de telefono: ", x.group())
else:
    print("No se encontro un numero de telefono")

#Pedir informacion a usuarios
correo = input("Ingrese su correo electronico: ")
print("El correo ingresado es: ", correo)

#POO
class Personaje:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def saludar(self):
        print("Hola, mi nombre es ", self , " y tengo ", self.edad, " años.")

alfred = Personaje("Alfred", 30)
alfred.saludar()

#manejo de archivos
#Verificar si existe un archivo y si no existe crearlo
if not os.path.exists("archivo.txt"):
    with open("archivo.txt", "w") as archivo:
        archivo.write("Este es un archivo de prueba.\n")
        archivo.write("Segunda linea del archivo.\n")
else:
    #Abrir un archivo en modo lectura
    with open("archivo.txt", "r") as archivo:
        contenido = archivo.read()
        print(contenido)