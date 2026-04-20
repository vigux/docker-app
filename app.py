import pandas as pd

# Crear un dataset simple (simulación)
data = {
    "Nombre": ["Ana", "Luis", "Carlos", "Marta"],
    "Edad": [23, 35, 29, 41],
    "Salario": [12000, 18000, 15000, 22000]
}

df = pd.DataFrame(data)

print("=== Dataset ===")
print(df)

print("\n=== Estadísticas ===")
print(df.describe())