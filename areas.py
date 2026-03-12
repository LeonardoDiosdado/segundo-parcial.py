import math

whiletrue:

print("menu de opciones")
print("1. triangulo")
print("2. cuadrado")
print("3. circulo")
print("4. pentagono")   
print("5. salir del menu")

opcion = input("selecciona una opcion")

if opcion=="1":
    print("1 selecionado: triangulo")
    base = float (input("ingresar la base:"))
    altura = float(input("ingresa la altura: "))
    area = (base * altura) /2 
    print("el area del triangulo es:")
    
elif opcion == "2":
    print("2 seleccionado: cuadrado")
    lado = float(input("ingrese el lado: "))
    area = lado * 2
    print("el area del cuadrado")
    
elif opcion == 3:
    print("3 seleccionado:circulo")
    radio = float (input("ingrese el radio:"))
    area = pi*radio ** 2
    print("el area del circulo es:")
    
elif opcion == 4:
    print("4 seleccionado: trapecio")
    perimetro = float(input("ingrese el perimetro:"))
    apotema = float(input("ingresa el apotema:"))
    area = ( perimetro * apotema) / 2
    print("el area del trapecio es:")
    
elif opcion == 5:
    print("5 seleccionado: rectangulo")
    lado = float(input("ingrese el lado: "))
    area = (base * altura)
    print("el area del rectangulo")
   
elif opcion == 6:
    print("saliendo a menu...")
    
Else
print("opcion no valida"):
    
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
