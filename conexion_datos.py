
import csv
import torch


# ==========================================
# 1. LEER ARCHIVO CSV
# ==========================================

ruta = "casas.csv"

filas = []

with open(ruta, "r", encoding="utf-8-sig", newline="") as archivo:

    lector = csv.DictReader(archivo)

    for fila in lector:
        filas.append(fila)


# ==========================================
# 2. VALIDAR DATASET
# ==========================================

if not filas:
    raise ValueError("El archivo CSV está vacío.")

columnas_requeridas = [
    "metros",
    "habitaciones",
    "banos",
    "piscina",
    "patio",
    "niveles",
    "sector",
    "antiguedad_anos",
    "balcon",
    "cantidad_closets",
    "terreno_m2",
    "precio_sin_verificar"
]

for columna in columnas_requeridas:

    if columna not in filas[0]:
        raise ValueError(
            f"Falta la columna: {columna}"
        )


# ==========================================
# 3. IDENTIFICAR SECTORES
# ==========================================

sectores = sorted({
    fila["sector"].strip()
    for fila in filas
})



# ==========================================
# 4. PROCESAR ENTRADAS Y ETIQUETAS
# ==========================================

entradas = []
etiquetas = []

for fila in filas:

    # Características numéricas

    caracteristicas = [

        float(fila["metros"]),
        float(fila["habitaciones"]),
        float(fila["banos"]),
        float(fila["piscina"]),
        float(fila["patio"]),
        float(fila["niveles"]),
        float(fila["antiguedad_anos"]),
        float(fila["balcon"]),
        float(fila["cantidad_closets"]),
        float(fila["terreno_m2"])

    ]

    # Codificación One-Hot del sector

    sector_codificado = [

        1.0 if fila["sector"].strip() == sector else 0.0
        for sector in sectores

    ]

    # Combinar todas las características

    vector = caracteristicas + sector_codificado

    entradas.append(vector)

    # Precio de la vivienda

    etiquetas.append([
        float(fila["precio_sin_verificar"])
    ])


# ==========================================
# 5. CONVERTIR A TENSORES PYTORCH
# ==========================================

X = torch.tensor(
    entradas,
    dtype=torch.float32
)

Y = torch.tensor(
    etiquetas,
    dtype=torch.float32
)


# ==========================================
# 6. INFORMACIÓN DEL DATASET
# ==========================================


# ==========================================
# 7. COMPROBACIÓN DE DATOS
# ==========================================
