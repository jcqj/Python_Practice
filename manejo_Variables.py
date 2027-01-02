
# Para mostrar el tipo de una vairable 'type'
x = 10
print(type(x))

# ---------- Forzado de tipo, CASTING
# FORZANDO ENTEROS
x = int(10)     # Valdra 10
y = int(2.8)    # Valdra 2
z = ("3")       # Valdra 3

# FORZANDO FLOTANTES
x = float(1)        # Valdra 1.0
y = float(2.8)      # Valdra 2.8
z = float("3.5")    # Valdra 3.5

# FORZANDO STRINGS
x = str("s1")   # Valdra 's1'
y = str(2)      # Valdra '2'    
z = str(3.5)    # Valdra '3.5'

# ---------- ENTRADA DE DATOS, INPUT()
# nombreIntroducido = input("Introduzca su nombre: ")

# Todo lo que ingresa por input es str, sí queremos un numero hay que castearlo
# numeroIntroducido = int(input("Introduzca un numero: "))

# ---------- CONTROL DE FLUJO
# CONDICIONALES

aa = 11
bb = 20
if ( aa < 10):
    if ( aa == 10):
        pass
    print(f'aa vale {aa}')
else:
    print(f'aa fuera de rango')

# OPERADOR TERNARIO
aa = 10
bb = 3
#X = true_Value if condition else else_Value
cc = (20 if aa > bb else 30)
print(cc)