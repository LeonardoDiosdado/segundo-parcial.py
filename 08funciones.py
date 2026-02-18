'''
Docstring for 08 funciones
las funciones en phyton son bloques de codigo reutilizables que realizan una tarea especifica
sirven para organizar, reutilizar y hacer mas claro el codigo.
¿para que sirven ?

- Evitan repetir codigo
- permiten dividir un problema grande en partes pequeñas.
- hacen el programa mas facil de mantener.
- mejoran la legibilidad
En phyton se definen con la palabra clave def:
copiar codigo
def nombre_funcion(parametros):
    #bloque de codigos
    return valor

'''

def nombre(): #funcionque no resive ni regresa nada
    print("hola mundo")
nombre()

def suma ():

    a=6
    b=7
    c=a+b
    
        
    a=3
    b=7
    C=a+b
    return C #siempre va al final
print(suma())


def multiplica (a,b):
    return

'''
operaciones basicas.py

realizar
1.- +
2.- -
3.- *
4.- /
5.- salir

pedri la opcion con un menu(), y cada operacion sera una funcion:
suma(), resta(), dividir(), multiplicar(), 

antes de limpiar pantalla mostrar resultado de la operacion

'''

import os

def menu():
    print("---- Grupos ico201-9 ----")
    
    print("Operaciones básicas:")
    
    print("1.- Suma (+)")
    print("2.- Resta (-)")
    print("3.- Multiplicación (*)")
    print("4.- División (/)")
    print("5.- Salir")
    opcion = input("\nIngrese la operación a realizar (1/2/3/4/5): ")
    return opcion

def suma(num1, num2):
    resultado = num1 + num2
    print(f"\nLa suma de {num1} y {num2} es {resultado}")

def resta(num1, num2):
    resultado = num1 - num2
    print(f"\nLa resta de {num1} y {num2} es {resultado}")

def multiplicar(num1, num2):
    resultado = num1 * num2
    print(f"\nLa multiplicación de {num1} y {num2} es {resultado}")

def dividir(num1, num2):
    if num2 == 0:
        print("\nError: No se puede dividir cero.")
    else:
        resultado = num1 / num2
        print(f"\nLa división de {num1} y {num2} es {resultado}")


while True:
    os.system("cls") 
    
    opcion_elegida = menu() 
    
    if opcion_elegida == '5':
        print("\nSalir del programa")
        break
        
    if opcion_elegida in ['1', '2', '3', '4']:
        print("\n") 
        n1 = int(input("Ingrese el primer número: "))
        n2 = int(input("Ingrese el segundo número: "))
        
        if opcion_elegida == '1':
            suma(n1, n2)
        elif opcion_elegida == '2':
            resta(n1, n2)
        elif opcion_elegida == '3':
            multiplicar(n1, n2)
        elif opcion_elegida == '4':
            dividir(n1, n2)
            
    else:
        print("\nOpción no válida. Intente de nuevo.")
        
    input("\nPresiona ENTER para continuar y limpiar la pantalla...")


