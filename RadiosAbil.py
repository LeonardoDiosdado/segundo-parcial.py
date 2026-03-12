import tkinder as tk

def deshabilitar():
    radio.config(estate="disable")
    
def deshabilitar():
    radio.config(estate="normal") 
    
ventana = tk.Tk()
ventana.title("control de radiobutton")
ventana.geometry("300x200")

opcion = tk. Intvar()
radio1 = tk.RadioButton(ventana, text= "opcion1", variable=opcion, value=1)
radio1.pack(pady=10)

tk.button(ventana,text="deshabilitar", command=deshabilitar).pack(pady=5)
tk.button(ventana,text="habilitar", command=habilitar).pack(pady=5)

ventana.mainloop()