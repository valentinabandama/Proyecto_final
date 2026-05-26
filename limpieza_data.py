import pandas as pd

archivo = "dataset_transportadora.xlsx"

clientes = pd.read_excel(archivo, sheet_name="Clientes_Pedidos")
vehiculos = pd.read_excel(archivo, sheet_name="Vehiculos")
distancias = pd.read_excel(archivo, sheet_name="Distancias")

# Limpiar nombres de columnas (evita espacios ocultos)
clientes.columns = clientes.columns.str.strip()
vehiculos.columns = vehiculos.columns.str.strip()
distancias.columns = distancias.columns.str.strip()

# SOLO columna real de tu dataset: peso_kg
if "peso_kg" in clientes.columns:
    clientes["peso_kg"] = pd.to_numeric(clientes["peso_kg"], errors="coerce")
    clientes = clientes[clientes["peso_kg"] > 0]
else:
    raise Exception("No existe la columna 'peso_kg' en Clientes_Pedidos")

# limpiar nulos generales
clientes = clientes.dropna()
vehiculos = vehiculos.dropna()

# convertir numéricos SOLO si existen
for col in vehiculos.columns:
    if col in ["Capacidad_kg", "capacidad_kg"]:
        vehiculos[col] = pd.to_numeric(vehiculos[col], errors="coerce")
    if col in ["Velocidad_promedio", "velocidad_promedio"]:
        vehiculos[col] = pd.to_numeric(vehiculos[col], errors="coerce")
    if col in ["Costo_km", "costo_km"]:
        vehiculos[col] = pd.to_numeric(vehiculos[col], errors="coerce")

distancias = distancias.dropna()

output_file = "dataset_limpio_transportadora.xlsx"

with pd.ExcelWriter(output_file) as writer:
    clientes.to_excel(writer, sheet_name="Clientes_Pedidos", index=False)
    vehiculos.to_excel(writer, sheet_name="Vehiculos", index=False)
    distancias.to_excel(writer, sheet_name="Distancias", index=False)

print("\nlimpieza dataset completado correctamente")



