import csv, os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

with open("casas.csv", encoding="utf-8-sig", newline="") as f:
    lector = csv.DictReader(f)
    filas = list(lector)

print("Columnas:", lector.fieldnames)
print("Filas:", len(filas))

errores = 0
for n, fila in enumerate(filas, start=2):
    for columna, valor in fila.items():
        if columna == "sector" and valor and valor.strip():
            continue
        try:
            float(valor)
        except (TypeError, ValueError):
            print(f"Línea {n}, columna {columna}: valor malo -> {valor!r}")
            errores += 1

print("Errores encontrados:", errores)
