'''
Docstring for promedio2parcial

nombre,edad,materia,calificacion

'''
import os

os.system("cls")

alumno = {
    "nombre": "Ana",
    "edad": 21,
    "carrera": "Ingeniería",
    "promedio": 8.3 
}

print("--- Estructura del Diccionario ---")
print(type(alumno))
print(alumno)
print("\n") 
print("--- INFORMACION DE EL ALUMNO ---")
print("Nombre: (alumno('nombre'))")
print("Edad: (alumno('edad')) años")
print("Carrera: (alumno('carrera'))")
print("Promedio: (alumno('promedio'))")