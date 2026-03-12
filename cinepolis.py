import tkinter as tk
from tkinter import messagebox

PRECIO_BASE_BOLETO = 12.0
MAX_BOLETOS_POR_PERSONA = 7

class Cineco:
    def __init__(self, root):
        self.root = root
        self.root.title("Cineco")
        self.root.geometry("600x550")  
     
        lbl_titulo_pagina = tk.Label(self.root, text="Practica Cinneco")


        frame_entradas = tk.Frame(self.root, **self.style_frame)
        frame_entradas.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 10))

        tk.Label(frame_entradas, text="Entradas", font=("Arial", 12, "bold", "italic"), **self.style_label).pack(anchor="w", padx=10, pady=5)

        container_grid_entradas = tk.Frame(frame_entradas, bg=self)
        container_grid_entradas.pack(fill=tk.X, padx=20, pady=10)

        tk.Label(container_grid_entradas, text="Nombre", **self.style_label).grid(row=0, column=0, sticky="w", pady=5)
        self.entry_nombre = tk.Entry(container_grid_entradas, **self.style_entry, width=30)
        self.entry_nombre.grid(row=0, column=1, sticky="w", padx=10, pady=5)

        tk.Label(container_grid_entradas, text="Cantidad Compradores", **self.style_label).grid(row=1, column=0, sticky="w", pady=5)
        self.entry_compradores = tk.Entry(container_grid_entradas, **self.style_entry, width=5)
        self.entry_compradores.grid(row=1, column=1, sticky="w", padx=10, pady=5)

        tk.Label(container_grid_entradas, text="Tarjeta Cineco", **self.style_label).grid(row=2, column=0, sticky="w", pady=5)
        self.radio_var = tk.StringVar(value="No") # Valor por defecto
        rb_frame = tk.Frame(container_grid_entradas, bg=self.color_fondo)
        rb_frame.grid(row=2, column=1, sticky="w", padx=10, pady=5)
        tk.Radiobutton(rb_frame, text="Sí", variable=self.radio_var, value="Si", bg=self.color_fondo, fg=self.color_texto, selectcolor=self.color_borde).pack(side=tk.LEFT)
        tk.Radiobutton(rb_frame, text="No", variable=self.radio_var, value="No", bg=self.color_fondo, fg=self.color_texto, selectcolor=self.color_borde).pack(side=tk.LEFT, padx=10)

        tk.Label(container_grid_entradas, text="Cantidad De Boletas", **self.style_label).grid(row=3, column=0, sticky="w", pady=5)
        self.entry_boletas = tk.Entry(container_grid_entradas, **self.style_entry, width=5)
        self.entry_boletas.grid(row=3, column=1, sticky="w", padx=10, pady=5)


        frame_logo = tk.Frame(self.root, bg=self.color_fondo)
        frame_logo.pack(fill=tk.X, padx=20, pady=10)

        logo_grid = tk.Frame(frame_logo, bg=self.color_fondo)
        logo_grid.pack(anchor="w")

        lbl_estrella = tk.Label(logo_grid, text="★", font=("Arial", 30), fg=self.color_amarillo, bg=self.color_fondo)
        lbl_estrella.grid(row=0, column=0, rowspan=2, padx=10)

        lbl_cinepolis = tk.Label(logo_grid, text="Cinépolis", font=("Arial", 22, "bold"), fg=self.color_texto, bg=self.color_fondo)
        lbl_cinepolis.grid(row=0, column=1, sticky="w")

        lbl_slogan = tk.Label(logo_grid, text="LA CAPITAL DEL CINE", font=("Arial", 9), fg=self.color_texto, bg=self.color_fondo)
        lbl_slogan.grid(row=1, column=1, sticky="w", pady=(0, 5))


        frame_salidas = tk.Frame(self.root, **self.style_frame)
        frame_salidas.pack(fill=tk.X, padx=20, pady=10)

        tk.Label(frame_salidas, text="Salidas", font=("Arial", 11, "bold", "italic"), **self.style_label).pack(anchor="w", padx=10, pady=5)

        container_grid_salidas = tk.Frame(frame_salidas, bg=self.color_fondo)
        container_grid_salidas.pack(fill=tk.X, padx=20, pady=10)

        tk.Label(container_grid_salidas, text="Valor a Pagar", **self.style_label).grid(row=0, column=0, sticky="w")
        self.output_valor = tk.Entry(container_grid_salidas, **self.style_entry, width=15, state="readonly", fg="#FF4500", font=("Arial", 11, "bold")) # Estado de solo lectura
        self.output_valor.grid(row=0, column=1, sticky="w", padx=10)


        frame_acciones = tk.Frame(self.root, **self.style_frame)
        frame_acciones.pack(fill=tk.X, padx=20, pady=20)

        tk.Label(frame_acciones, text="Acciones", font=("Arial", 11, "bold", "italic"), **self.style_label).pack(anchor="w", padx=10, pady=5)

        container_botones = tk.Frame(frame_acciones, bg=self.color_fondo)
        container_botones.pack(pady=10)

        btn_procesar = tk.Button(container_botones, text="Procesar", command=self.procesar_compra, **self.style_button)
        btn_procesar.pack(side=tk.LEFT, padx=10)

        btn_salir = tk.Button(container_botones, text="Salir", command=self.root.destroy, **self.style_button)
        btn_salir.pack(side=tk.LEFT, padx=10)

    def procesar_compra(self):
        """Implementa la lógica de cálculo y validación basada en las reglas especificadas."""
        try:
            nombre = self.entry_nombre.get().strip()
            num_compradores_str = self.entry_compradores.get().strip()
            num_boletas_str = self.entry_boletas.get().strip()
            tiene_cineco = self.radio_var.get() == "Si"

            if not nombre or not num_compradores_str or not num_boletas_str:
                raise ValueError("Error de Datos: Por favor rellene todos los campos (Nombre y cantidades).")

            num_compradores = int(num_compradores_str)
            num_boletas = int(num_boletas_str)

            if num_compradores <= 0 or num_boletas <= 0:
                raise ValueError("Error de Cantidad: Las cantidades deben ser números enteros mayores que cero.")

            maximo_permitido = num_compradores * MAX_BOLETOS_POR_PERSONA
            if num_boletas > maximo_permitido:
                mensaje_error_limite = (
                    f"Aviso de Límite:\nNo se pueden comprar más de {maximo_permitido} boletos "
                    f"para {num_compradores} persona(s) (máximo {MAX_BOLETOS_POR_PERSONA} por persona)."
                )
                messagebox.showerror("Error de Compra", mensaje_error_limite)
                self.output_valor.config(state="normal")
                self.output_valor.delete(0, tk.END) 
                self.output_valor.config(state="readonly")
                return 

            costo_inicial = num_boletas * PRECIO_BASE_BOLETO

            porcentaje_descuento_boletas = 0.0

            if num_boletas > 5:
                porcentaje_descuento_boletas = 0.15
            elif 3 <= num_boletas <= 5:
                porcentaje_descuento_boletas = 0.10

            total_con_desc1 = costo_inicial * (1 - porcentaje_descuento_boletas)

            porcentaje_descuento_cineco = 0.0
            if tiene_cineco:
                porcentaje_descuento_cineco = 0.10

            total_final = total_con_desc1 * (1 - porcentaje_descuento_cineco)

            self.output_valor.config(state="normal")
            self.output_valor.delete(0, tk.END) 
            self.output_valor.insert(0, f"${total_final:.2f}")
            self.output_valor.config(state="readonly") 

            resumen = (
                f"Compra Procesada para: {nombre}\n\n"
                f"Boletos permitidos: {maximo_permitido}\n"
                f"Boletos comprados: {num_boletas}\n\n"
                f"Costo Base: ${costo_inicial:.2f}\n"
                f"Descuento Boletos ({int(porcentaje_descuento_boletas*100)}%): -${costo_inicial * porcentaje_descuento_boletas:.2f}\n"
                f"Descuento CINECO ({int(porcentaje_descuento_cineco*100)}%): -${total_con_desc1 * porcentaje_descuento_cineco:.2f}\n"
                f"---------------------------------\n"
                f"TOTAL FINAL: ${total_final:.2f}"
            )
            messagebox.showinfo("Resumen de Compra", resumen)

        except ValueError as e:
            if "invalid literal" in str(e):
                messagebox.showerror("Error de Entrada", "Por favor ingrese números enteros válidos en 'Cantidad'.")
            else:
                messagebox.showerror("Error", str(e))
        except Exception as e:  
            messagebox.showerror("Error Inesperado", f"Ocurrió un error: {str(e)}")

if __name__ == "__main__": 
    root = tk.Tk()
    app = Cineco(root)
    root.mainloop()