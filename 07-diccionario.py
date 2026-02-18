'''
Docstring for 07-diccionario
¿que es un diccionario?

un diccionario es una estructura de datos que almacena informacion en 
pares clave-valor

no se accede por posicion, sino por clave.

ejemplo:
alumno = {
    "nombre": "ana",
    "edad":21,
    "carrera": "INGENIERIA"
}

'''

alumno = {
    "nombre": "ana",
    "edad":21,
    "carrera": "INGENIERIA"
    }
print(type(alumno))
print(alumno)

print("print(alumno['nombre']) = ",alumno["nombre"])
print("print(alumno.get('edad')) = ",alumno.get("edad")

#agregar o modificar valores
alumno ["promedio"]=9.2
print(alumno)
alumno ["edad"]=22
print(alumno)

#recorrer un diccionario
for clave in alumno:
    print(clave)
    print(clave), ":", alummno [clave])
    #funciones utiles para diccionarios
    print("cantidad de pares clave-valor:",len(alumno))
    print("claves del diccionario:",alumno.keys())
    print("valores del diccionario:",alumno.values())
    print("pares clave-valor:",alumno.items())
    
    alumno1= {
        "nombre":"",
        "edad": 0,
        "carrera":"ingenieria"
    }
    
