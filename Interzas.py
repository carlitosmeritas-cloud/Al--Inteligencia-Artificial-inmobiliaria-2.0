import tkinter as tk
from tkinter import ttk

BLANCO = "#FFFFFF"
AZUL = "#1D4E89"
TEXTO = "#1F2933"
ROJO = "#B42318"

# (texto visible, clave, valor inicial). El orden es el mismo que usa el modelo.
CAMPOS = [
    ("Metros de construcción (m²)", "metros", "120"),
    ("Habitaciones", "habitaciones", "3"),
    ("Baños", "banos", "2"),
    ("Piscina", "piscina", 0),
    ("Patio", "patio", 1),
    ("Niveles", "niveles", "1"),
    ("Antigüedad (años)", "antiguedad", "10"),
    ("Balcón", "balcon", 0),
    ("Cantidad de closets", "closets", "2"),
    ("Terreno (m²)", "terreno", "150"),
]


def abrir_interfaz(predecir, sectores, mostrar_grafica):
    ventana = tk.Tk()
    ventana.title("🏚️ IA Inmobiliaria 2.0")
    ventana.configure(bg=BLANCO)
    ventana.geometry("600x700")        # ancho x alto
    ventana.resizable(True, True)      # permite agrandarla y maximizarla
    ventana.tk.call("tk", "scaling", 1.6)  # agranda letras y campos

    estilo = ttk.Style(ventana)
    estilo.theme_use("clam")
    estilo.configure("TCombobox", fieldbackground=BLANCO, background=BLANCO)
    estilo.map("TCombobox", fieldbackground=[("readonly", BLANCO)])

    marco = tk.Frame(ventana, bg=BLANCO, padx=30, pady=24)
    marco.pack()

    tk.Label(marco, text="¿Cuánto cuesta la casa?", bg=BLANCO, fg=AZUL,
             font=("Segoe UI", 18, "bold")).grid(
        row=0, column=0, columnspan=2, sticky="w", pady=(0, 16))

    def etiqueta(texto, fila):
        tk.Label(marco, text=texto, bg=BLANCO, fg=TEXTO,
                 font=("Segoe UI", 11)).grid(
            row=fila, column=0, sticky="w", pady=4, padx=(0, 24))

    etiqueta("Sector", 1)
    sector = ttk.Combobox(marco, values=sectores, state="readonly", width=24)
    sector.current(0)
    sector.grid(row=1, column=1, sticky="w")

    variables = {}
    for fila, (texto, clave, inicial) in enumerate(CAMPOS, start=2):
        etiqueta(texto, fila)
        if isinstance(inicial, int):  # campos de sí o no
            var = tk.IntVar(value=inicial)
            control = tk.Checkbutton(
                marco, text="Sí", variable=var, bg=BLANCO, fg=TEXTO,
                activebackground=BLANCO, selectcolor=BLANCO)
        else:
            var = tk.StringVar(value=inicial)
            control = tk.Entry(
                marco, textvariable=var, width=27, bg=BLANCO, fg=TEXTO,
                relief="solid", bd=1)
        control.grid(row=fila, column=1, sticky="w")
        variables[clave] = var

    resultado = tk.Label(marco, text="Completa los datos y calcula el precio.",
                         bg=BLANCO, fg=TEXTO, font=("Segoe UI", 12),
                         wraplength=420)

    def calcular(evento=None):
        datos = []
        for texto, clave, _ in CAMPOS:
            try:
                valor = float(str(variables[clave].get()).replace(",", "."))
                if not 0 <= valor < 100000:
                    raise ValueError
            except ValueError:
                resultado.config(text=f"Escribe un número válido en: {texto}",
                                 fg=ROJO, font=("Segoe UI", 12))
                return
            datos.append(valor)

        if datos[0] == 0:
            resultado.config(text="Los metros deben ser mayores que 0.",
                             fg=ROJO, font=("Segoe UI", 12))
            return

        precio = predecir(datos, sector.get())
        resultado.config(text=f"Precio estimado: RD$ {precio:,.0f}",
                         fg=AZUL, font=("Segoe UI", 17, "bold"))

    fila = len(CAMPOS) + 2
    tk.Button(marco, text="Calcular precio", command=calcular, bg=AZUL,
              fg=BLANCO, activebackground="#163B68", activeforeground=BLANCO,
              relief="flat", font=("Segoe UI", 12, "bold"), pady=6).grid(
        row=fila, column=0, columnspan=2, sticky="ew", pady=(18, 10))
    resultado.grid(row=fila + 1, column=0, columnspan=2, pady=6)
    tk.Button(marco, text="Ver gráfica del error", command=mostrar_grafica,
              bg=BLANCO, fg=AZUL, relief="flat",
              activebackground=BLANCO).grid(
        row=fila + 2, column=0, columnspan=2)

    ventana.bind("<Return>", calcular)
    ventana.mainloop()
