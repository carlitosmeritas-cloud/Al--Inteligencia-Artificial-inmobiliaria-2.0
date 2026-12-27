import csv
import torch
import torch.nn as nn
import matplotlib.pyplot as plt
from conexion_datos import X, Y, sectores
from interfas import abrir_interfaz



print("=" * 60)
print("🤖 IA - INTELIGENCIA ARTIFICIAL INMOBILIARIA 2.0")
print("=" * 60)

torch.manual_seed(42)  # mismos resultados en cada ejecución


# ==========================================
# NORMALIZAR DATOS
# ==========================================

X_media = X.mean(dim=0)
X_desv = X.std(dim=0)
X_desv[X_desv == 0] = 1

# Logaritmo del precio: así nunca salen precios negativos
Y_log = torch.log(Y)
Y_media = Y_log.mean()
Y_desv = Y_log.std()

X_norm = (X - X_media) / X_desv
Y_norm = (Y_log - Y_media) / Y_desv


# ==========================================
# RED NEURONAL Y ENTRENAMIENTO
# ==========================================
torch.manual_seed(42)

modelo = nn.Sequential(
    nn.Linear(X.shape[1], 32),
    nn.ReLU(),
    nn.Linear(32, 16),
    nn.ReLU(),
    nn.Linear(16, 1)
)

optimizer = torch.optim.AdamW(modelo.parameters(), lr=0.01, weight_decay=0.1)
funcion_perdida = nn.MSELoss()
historial_loss = []
epocas = 5000

print("\n🚀 INICIANDO ENTRENAMIENTO...\n")

for epoca in range(epocas):
    loss = funcion_perdida(modelo(X_norm), Y_norm)

    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

    historial_loss.append(loss.item())

    if (epoca + 1) % 1000 == 0:
        print(f"Época: {epoca + 1} | Error: {loss.item():.5f}")

modelo.eval()
print("\n✅ ENTRENAMIENTO FINALIZADO")


# ==========================================
# PREDICCIÓN Y GRÁFICA
# ==========================================





# ===== REGRESIÓN LINEAL =====
def entrenar(m, filas):
    opt = torch.optim.AdamW(m.parameters(), lr=0.01, weight_decay=0.1)
    for _ in range(1000):
        loss = funcion_perdida(m(X_norm[filas]), Y_norm[filas])
        opt.zero_grad()
        loss.backward()
        opt.step()
    return m.eval()

def crear_red():
    return nn.Sequential(nn.Linear(X.shape[1], 32), nn.ReLU(),
                         nn.Linear(32, 16), nn.ReLU(), nn.Linear(16, 1))

# Comparar: entrenar con 80% y probar con el 20% restante
idx = torch.randperm(len(X))
corte = int(len(X) * 0.8)
reales = (Y[idx[corte:]] / 1e6).flatten().tolist()   # en millones
resultados = {}

for nombre, m in [("Regresión lineal", nn.Linear(X.shape[1], 1)),
                  ("Red neuronal", crear_red())]:
    entrenar(m, idx[:corte])
    with torch.no_grad():
        pred = torch.exp(m(X_norm[idx[corte:]]) * Y_desv + Y_media)
    error = (pred - Y[idx[corte:]]).abs().mean().item()
    resultados[nombre] = (pred / 1e6).flatten().tolist()

def predecir(datos, nombre_sector):
    if nombre_sector not in sectores:
        raise ValueError("Sector no encontrado.")

    sector_codificado = [1.0 if s == nombre_sector else 0.0 for s in sectores]
    entrada = torch.tensor([datos + sector_codificado], dtype=torch.float32)
    entrada = (entrada - X_media) / X_desv

    with torch.no_grad():
        salida = modelo(entrada)

    # Volver de la escala normalizada a pesos dominicanos
    return torch.exp(salida * Y_desv + Y_media).item()


def mostrar_grafica():

    fig, ejes = plt.subplots(1, 2, figsize=(5, 5))
    for eje, (nombre, pred) in zip(ejes, resultados.items()):
        tope = max(reales + pred)
        eje.scatter(reales, pred, label="Casas de prueba")
        eje.plot([0, tope], [0, tope], "r--", label="Predicción perfecta")
        eje.set_title(nombre)
        eje.set_xlabel("Precio del CSV (millones RD$)")
        eje.set_ylabel("Precio predicho (millones RD$)")
        eje.legend()
        eje.grid(True)




        plt.subplot(1, 2, 2)
        plt.plot(historial_loss, label="LOSS ERROR DEL MODELO")
        plt.title("LOSS ERROR Y ÉPOCAS DEL MODELO")
        plt.xlabel("Épocas")
        plt.ylabel("Error (Loss)")
        plt.legend()
        plt.grid(True)

        plt.tight_layout()
        plt.show()



if __name__ == "__main__":
    abrir_interfaz(predecir, sectores, mostrar_grafica)
    print("\n🤖 SISTEMA FINALIZADO")
