import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import cv2
from filters import (
    filtro_media, filtro_gaussiano, filtro_mediana, 
    filtro_maximo, filtro_minimo
)
from noise import (
    ruido_gaussiano, ruido_sal_pimienta, ruido_multiplicativo
)


class MarcoImagen:
    def __init__(self, root, titulo):
        frame = tk.Frame(root, bd=2, relief="solid", padx=5, pady=5)
        self.frame = frame

        etiqueta_titulo = tk.Label(frame, text=titulo, font=("Arial", 11, "bold"))
        etiqueta_titulo.pack()

        # Panel imagen
        panel_imagen = tk.Frame(frame, bd=2, relief="ridge", width=220, height=220)
        panel_imagen.pack(side=tk.TOP, pady=5)
        panel_imagen.pack_propagate(False)

        self.etiqueta_imagen = tk.Label(panel_imagen, text="Sin imagen", bg="lightgray")
        self.etiqueta_imagen.pack(expand=True, fill="both")

        # Botón cargar debajo del recuadro
        self.boton_cargar = tk.Button(frame, text="Cargar Imagen", width=18, command=self.cargar_imagen)
        self.boton_cargar.pack(pady=5)

        # Panel controles de ruido
        panel_ruido = tk.Frame(frame)
        panel_ruido.pack(pady=5)

        # Ruido Gaussiano
        fila_gauss = tk.Frame(panel_ruido)
        fila_gauss.pack(anchor="w", pady=2)
        tk.Label(fila_gauss, text="σ Gauss").pack(side="left", padx=2)
        self.sigma_gauss = tk.Scale(fila_gauss, from_=1, to=100, orient="horizontal", length=80)
        self.sigma_gauss.set(25)
        self.sigma_gauss.pack(side="left")
        tk.Button(fila_gauss, text="Ruido Gauss", command=lambda: self.aplicar_ruido("gaussiano")).pack(side="left", padx=3)

        # Ruido Sal y Pimienta
        fila_sp = tk.Frame(panel_ruido)
        fila_sp.pack(anchor="w", pady=2)
        tk.Label(fila_sp, text="Prob S&P").pack(side="left", padx=2)
        self.prob_sp = tk.Scale(fila_sp, from_=1, to=50, orient="horizontal", length=80)
        self.prob_sp.set(5)
        self.prob_sp.pack(side="left")
        tk.Button(fila_sp, text="Ruido S&P", command=lambda: self.aplicar_ruido("sal_pimienta")).pack(side="left", padx=3)

        # Ruido Multiplicativo
        fila_mult = tk.Frame(panel_ruido)
        fila_mult.pack(anchor="w", pady=2)
        tk.Label(fila_mult, text="σ Mult").pack(side="left", padx=2)
        self.sigma_mult = tk.Scale(fila_mult, from_=1, to=100, orient="horizontal", length=80)
        self.sigma_mult.set(30)
        self.sigma_mult.pack(side="left")
        tk.Button(fila_mult, text="Ruido Mult", command=lambda: self.aplicar_ruido("multiplicativo")).pack(side="left", padx=3)

        # Panel filtros 2x3
        panel_filtros = tk.Frame(frame)
        panel_filtros.pack(pady=5)

        botones = [
            ("Filtro Media", "media"),
            ("Filtro Gauss", "gaussiano"),
            ("Filtro Mediana", "mediana"),
            ("Filtro Máximo", "maximo"),
            ("Filtro Mínimo", "minimo"),
        ]

        fila_quitar_boton = tk.Frame(frame)
        fila_quitar_boton.pack(pady=6)
        
        tk.Button(frame, text="Quitar filtros", width=12, command=self.eliminar_filtros).pack(side="left", padx=3)
        tk.Button(frame, text="Quitar ruido", width=12, command=self.eliminar_ruido).pack(side="left", padx=3)

        for i, (texto, tipo) in enumerate(botones):
            fila, col = divmod(i, 3)
            b = tk.Button(panel_filtros, text=texto, width=12,
                          command=lambda t=tipo: self.aplicar_filtro(t))
            b.grid(row=fila, column=col, padx=3, pady=3)

        self.imagen_original = None
        self.imagen_sin_ruido = None 
        self.imagen_actual = None
        self.filtro_history = []

    def carga_todos_los_filtros(self, base_img):
        """Aplica todos los filtros del historial a la imagen base."""
        img = base_img.copy()
        for tipo, params in self.filtro_history:
            if tipo == "media":
                img = filtro_media(img, **params)
            elif tipo == "gaussiano":
                img = filtro_gaussiano(img, **params)
            elif tipo == "mediana":
                img = filtro_mediana(img, **params)
            elif tipo == "maximo":
                img = filtro_maximo(img, **params)
            elif tipo == "minimo":
                img = filtro_minimo(img, **params)
        return img
    
    def cargar_imagen(self):
        """Carga una imagen desde el sistema de archivos."""
        ruta = filedialog.askopenfilename(filetypes=[("Imágenes", "*.jpg *.png *.jpeg")])
        if ruta:
            img = cv2.imread(ruta, cv2.IMREAD_GRAYSCALE)
            self.imagen_original = img
            self.imagen_sin_ruido = img.copy()
            self.filtro_history = []
            self.imagen_actual = img.copy()
            self.mostrar_imagen(self.imagen_actual)

    def mostrar_imagen(self, img):
        """Muestra la imagen en el panel correspondiente."""
        img_redimensionada = cv2.resize(img, (220, 220))
        imgtk = ImageTk.PhotoImage(image=Image.fromarray(img_redimensionada))
        self.etiqueta_imagen.config(image=imgtk, text="")
        self.etiqueta_imagen.imgtk = imgtk

    def aplicar_ruido(self, tipo_ruido):
        """Aplica el tipo de ruido especificado a la imagen actual."""
        if self.imagen_actual is None:
            return
        if tipo_ruido == "gaussiano":
            sigma = self.sigma_gauss.get()
            resultado = ruido_gaussiano(self.imagen_actual, media=0, desviacion=sigma)
        elif tipo_ruido == "sal_pimienta":
            prob = self.prob_sp.get() / 100
            resultado = ruido_sal_pimienta(self.imagen_actual, prob=prob)
        elif tipo_ruido == "multiplicativo":
            sigma = self.sigma_mult.get() / 200
            resultado = ruido_multiplicativo(self.imagen_actual, media=0, desviacion=sigma)
        self.imagen_sin_ruido = resultado
        self.imagen_actual = self.carga_todos_los_filtros(self.imagen_sin_ruido)
        self.mostrar_imagen(self.imagen_actual)

    def aplicar_filtro(self, tipo_filtro):
        """Aplica el tipo de filtro especificado a la imagen actual."""
        if self.imagen_actual is None:
            return
        params = {'tamano': 3}
        if tipo_filtro == "media":
            resultado = filtro_media(self.imagen_actual, **params)
        elif tipo_filtro == "gaussiano":
            resultado = filtro_gaussiano(self.imagen_actual, **params)
        elif tipo_filtro == "mediana":
            resultado = filtro_mediana(self.imagen_actual, **params)
        elif tipo_filtro == "maximo":
            resultado = filtro_maximo(self.imagen_actual, **params)
        elif tipo_filtro == "minimo":
            resultado = filtro_minimo(self.imagen_actual, **params)
        self.filtro_history.append((tipo_filtro, params))
        self.imagen_actual = resultado
        self.mostrar_imagen(self.imagen_actual)

    def eliminar_filtros(self):
        """Elimina todos los filtros aplicados y restaura la imagen sin ruido."""
        if self.imagen_sin_ruido is None:
            return
        self.filtro_history = []
        self.imagen_actual = self.imagen_sin_ruido.copy()
        self.mostrar_imagen(self.imagen_actual)

    def eliminar_ruido(self):
        """Elimina el ruido aplicado y restaura la imagen original."""
        if self.imagen_original is None:
            return
        # Restaurar la base sin ruido a la original
        self.imagen_sin_ruido = self.imagen_original.copy()
        self.imagen_actual = self.carga_todos_los_filtros(self.imagen_sin_ruido)
        self.mostrar_imagen(self.imagen_actual)
