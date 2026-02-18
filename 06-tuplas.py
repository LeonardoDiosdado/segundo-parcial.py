




tupla=(1,2,3,4,5,2,3,2)

print(type(tupla))
print(tupla)
print("el elemento de la tupla es:", tupla[2])

for i in tupla:
    print(i)
    
    print("la cantidad de elementos de la tupla es:",len(tupla))
    print("la cantidad de veces que se repita el numero 2 es: ",tupla.count(2))
    print("el indice del numero 3 es: ",tupla.index(3))
    
    tupla=[1]=30
    
    datos= ("juan",20, true)
    #tupla de un solo elemento (ojo con la coma):
    una_tupla = (5)
    print(datos)
    print(una_tupla)
    