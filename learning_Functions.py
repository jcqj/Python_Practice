
# Sintaxis para declarar una función
'''
def nombre_de_la_funcion(arg1, arg2, ...argN):
    sentencias
    return      -> Opcional
'''

def suma(a,b):  # Definimos funcion suma con 2 parametros
    return a+b  # Retornamos la suma de los 2 parametros dados

print(suma(3,4))    # Llamamos la funcion y mostramos mediante print

def mostrar_mensaje(str1, str2): # Definimos funcion con 2 parametros
    print(str1, str2)            # Imprimimos en pantalla, 'return' no es obligatorio.

# mostrar_mensaje("Practicando" , "Python")

# Funciones anidadas
def func_principal(a):  # Funcion principal
    print(a)
    aa=100

    def func_anidada(b):    # Definimos una funcion anidada
        print(b)

    func_anidada(aa)        # Llamamos a funcion anidada en el scope al que pertenece

# func_principal(15)

# Recursividad
def factorial(x):
    if x > 1:
        return x * factorial(x-1)
    else:
        return 1

# Devolver multiples valores
def maxmin(lista):
    return max(lista), min(lista) # Retorna tupla de 2 elementos

llista = [1,3,5,6,0]
maximo , minimo = maxmin(llista)  # Retorna los 2 elementos a 2 variables

# print(minimo, maximo, sep= ' ')   # Con 'sep' definimos como van a separarse las variables.


# EJERCICIO 1: Hallar factores de un número.
def hallar_factores(aa):
    # print(f"el numero ingresado es {aa}")
    i=1
    while(i <= aa):
        # print(f"En while on {aa} y {i}")
        if((aa%i) == 0):
            print(f"{aa} / {i} = {aa/i}")
        i+=1 

# hallar_factores(12)

# Se le pueden pasar colección de argumentos con *args o **Kargs.
def fun1(*args):
    print(args)

def fun2(**Kargs):
    print(Kargs)

# EJERCICIO COMPUESTO:
'''
    Crea una función log que acepte cualquier número de argumentos y los imprima por pantalla en una misma línea. La línea debe empezar con el prefijo ‘LOG: ’.
'''

def funLog(*args):
    # print(f'LOG {args}')
    print("LOG: " , end="")
    print(*args)
funLog(1,2,3,4,5)

'''
    Modifica la función log para que usuario pueda especificar cualquier prefijo que desee.
'''

def funLog1(*args, prefix):
    # print(f'{LOG} {args}')
    print(prefix, end="")
    print(*args)
funLog1(11,2,3,4,5, prefix="LOOG: ")

'''
    Modifica la función log para que el prefijo tenga el valor por defecto ‘LOG: ’.
'''
def funLog2(*args, prefix = "LOG: "):
    # print(f'{LOG} {args}')
    print(prefix, end="")
    print(*args)
funLog2(11,2,3,4,5)