import tkinter as tk
from servicios.garaje_servicio import GarajeServicio
from ui.app_tkinter import AppTkinter

def main():
    servicio = GarajeServicio()

    root = tk.Tk()
    AppTkinter(root, servicio)
    root.mainloop()

if __name__ == "__main__":
    main()