import tkinter as tk
from tkinter import ttk, messagebox

class AppTkinter:

    def __init__(self, root, servicio):

        self.root = root
        self.servicio = servicio

        self.root.title("Sistema de Garaje")
        self.root.geometry("650x450")
        self.root.configure(bg="#2C3E50")

        self.crear_interfaz()


    def crear_interfaz(self):

        # TITULO
        titulo = tk.Label(
            self.root,
            text="Sistema de Garaje",
            font=("Segoe UI",16,"bold"),
            bg="#2C3E50",
            fg="white"
        )
        titulo.pack(pady=10)


        # FORMULARIO
        frame_form = tk.Frame(self.root,bg="#2C3E50")
        frame_form.pack()

        tk.Label(frame_form,text="Placa",bg="#2C3E50",fg="white").grid(row=0,column=0,padx=10)
        self.entry_placa = tk.Entry(frame_form)
        self.entry_placa.grid(row=1,column=0,padx=10)

        tk.Label(frame_form,text="Marca",bg="#2C3E50",fg="white").grid(row=0,column=1,padx=10)
        self.entry_marca = tk.Entry(frame_form)
        self.entry_marca.grid(row=1,column=1,padx=10)

        tk.Label(frame_form,text="Propietario",bg="#2C3E50",fg="white").grid(row=0,column=2,padx=10)
        self.entry_propietario = tk.Entry(frame_form)
        self.entry_propietario.grid(row=1,column=2,padx=10)


        # BOTONES
        frame_botones = tk.Frame(self.root,bg="#2C3E50")
        frame_botones.pack(pady=10)

        tk.Button(
            frame_botones,
            text="Registrar",
            bg="#27AE60",
            fg="white",
            command=self.agregar_vehiculo
        ).pack(side="left",padx=10)

        tk.Button(
            frame_botones,
            text="Limpiar",
            bg="#E74C3C",
            fg="white",
            command=self.limpiar
        ).pack(side="left")


        # ESTILO TABLA
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview.Heading",
            background="#2980B9",
            foreground="white",
            font=("Segoe UI",10,"bold")
        )


        # TABLA
        self.tabla = ttk.Treeview(
            self.root,
            columns=("placa","marca","propietario"),
            show="headings"
        )

        self.tabla.heading("placa",text="Placa")
        self.tabla.heading("marca",text="Marca")
        self.tabla.heading("propietario",text="Propietario")

        self.tabla.pack(fill="both",expand=True,padx=20,pady=10)


    def agregar_vehiculo(self):

        placa = self.entry_placa.get()
        marca = self.entry_marca.get()
        propietario = self.entry_propietario.get()

        exito,mensaje = self.servicio.agregar_vehiculo(placa,marca,propietario)

        if exito:
            self.actualizar_tabla()
            self.limpiar()
            messagebox.showinfo("Correcto",mensaje)
        else:
            messagebox.showwarning("Error",mensaje)


    def actualizar_tabla(self):

        for item in self.tabla.get_children():
            self.tabla.delete(item)

        for vehiculo in self.servicio.listar_vehiculos():
            self.tabla.insert(
                "",
                "end",
                values=(vehiculo.placa,vehiculo.marca,vehiculo.propietario)
            )


    def limpiar(self):

        self.entry_placa.delete(0,tk.END)
        self.entry_marca.delete(0,tk.END)
        self.entry_propietario.delete(0,tk.END)