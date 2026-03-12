
from tkinter import ttk

def mostrar_texto():
        texto=entrada.get() 
        label_resultado.config(text=f"escribiste: {texto}")
    
ventana =tk.Tk()
ventana.title("ejemplo con entry")
ventana.geometry("400x300")


entrada = tk.entry(ventana,text="enviar", command=mostrar_texto)
boton.pack()

label_resultado =ttk.Label(ventana, text="")
label_resultado.pack(pady=10)

ventana.mainloop()