import tkinter as tk

#creamos la ventana principal
ventana= tk.Tk()

ventana. title("mi primera aplicacion")
#le damos el tamaño de la ventana
ventana.geometry("400x300")

#creamos una etiqueta
etiqueta = tk. label (ventana, text="hola mundo",
                        front=("arial",16,"bold"))
etiqueta.pack(pady=20)
#mostramos la etiqueta en la ventana
ventana.mainloop()