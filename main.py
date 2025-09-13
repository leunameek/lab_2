import tkinter as tk
from ui import MarcoImagen


# ================== MAIN ================== #

root = tk.Tk()
root.title("Ruido y Filtros")
root.geometry("1660x610")

marcos = []
for i in range(4):
    marcos.append(MarcoImagen(root, f"Imagen {i+1}"))

marcos[0].frame.grid(row=0, column=0, padx=5, pady=5)
marcos[1].frame.grid(row=0, column=1, padx=5, pady=5)
marcos[2].frame.grid(row=0, column=2, padx=5, pady=5)
marcos[3].frame.grid(row=0, column=3, padx=5, pady=5)

root.mainloop()