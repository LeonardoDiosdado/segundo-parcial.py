import tkinter as tk
from tkinter import messagebox


def calcular():
    try:
        num1 = float(entrada1.get())
        num2 = float(entrada2.get())
        operacion = opcion.get()
        
        if operacion == 1:
            resultado = num1 + num2
        elif operacion == 2:
            resultado
        elif operacion == 3:
            resultado = num1 * num2
        elif operacion == 4:
            if num2 == 0:
                messagebox.showerror("error", "no se puede dividir entre cero")
                
                return
            resultado = num1 / num2
        else:
            messagebox.showwarning("advertencia", "selecciona una operacion")
            return
        
        etiqueta_resultado.config(text=f"resultado:"{resultado}")
                                  
    except ValueError:
        messagebox.showerror("error", "por favor ingresa numeros Validos")
        
#ventana principal
ventana = tk.Tk()
ventana.title("Calculadora con Radiobotones")
ventana.geometry("350x300")

#entradas
tk.label(ventana, tect="primer numero:").pack(pady=5)
entrada1.pack()

tk.label(ventana, text="segundo numero:").pack(pady=5)
