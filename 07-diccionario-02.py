import os 
os.system("cls")
alumnos = []
while true:
    try:
        num = int(input("¿cuantos alumnos quieres ingresar? "))
        break # si la convercion es exitosa salimos del bucle
    except ValueError
    
    
    
    for i in range(num):
        nombre= input("nombre del alumno: ")
        edad = int (input("edad del alumno"))
        materia = input("materia del alumno")
        calificacion = float(input("calificacion del alumno:"))
        
    alumno = {
        "nombre": nombre,
        "edad": edad,
        "materia": materia,
        "calificacion": calificacion
    }
    alumnos.append(alumno)
    
#mostrar la cantidad de alumnos ingresados

os.system("cls")
print(f"se ingresaron {len(alumnos)} alumnos")
#calcular el promedio de calificaciones
if alumnos:
    total_calificaciones = sum(alumno["calificacion"] for alumno in alumnos)
    promedio = total_calificaciones / len(alumnos)
    print(f"promedio de calificaciones: {promedio}")
else:
    print("no se ingresaron calificaciones.")
    
#mostrar la lista completa de alumnos
print("lista completa de alumnos:")
for alumno in alumnos:
    print(alumno)