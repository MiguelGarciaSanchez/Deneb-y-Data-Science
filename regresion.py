import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Configuración de parámetros

np.random.seed(23)  # Para reproducibilidad

def relacion_lineal():
    n = 100             # Número de puntos
    pendiente = 2.5
    intercepto = 10
    ruido = 2         # Intensidad del ruido aleatorio

    # Generación de datos
    x = np.linspace(0, 10, n)
    error = np.random.normal(0, ruido, n)
    y = pendiente * x + intercepto + error

    # Crear DataFrame y exportar a CSV
    df = pd.DataFrame({'x': x, 'y': y})
    df["Experimento"] = "lineal"    

    plt.scatter(x, y, alpha=0.6)
    plt.plot(x, pendiente*x + intercepto, color='red', lw=2)
    plt.title('Datos con Relación Lineal')
    plt.xlabel('Variable Independiente (x)')
    plt.ylabel('Variable Dependiente (y)')
    plt.show()
    return df


def relacion_cuadratica():

    # Configuración de parámetros
    n = 200             # Número de puntos (más puntos para mejor visualización)
    a = 1.5             # Coeficiente cuadrático
    b = -3.0            # Coeficiente lineal
    c = 15              # Término constante
    ruido = 4         # Intensidad del ruido aleatorio

    # Generación de datos
    x = np.linspace(-5, 5, n)
    error = np.random.normal(0, ruido, n)
    y = a * x**2 + b * x + c + error

    # Crear DataFrame y exportar a CSV
    df = pd.DataFrame({'x': x, 'y': y})
    df["Experimento"] = "Cuadratico"  

    # Mostrar primeros registros
    print("Primeros 5 registros:")
    print(df.head())
    print(f"\nParámetros reales: y = {a}x² + {b}x + {c}")



    plt.figure(figsize=(10, 6))
    plt.scatter(x, y, alpha=0.6, label='Datos con ruido')
    x_smooth = np.linspace(-5, 5, 300)
    y_smooth = a * x_smooth**2 + b * x_smooth + c
    plt.plot(x_smooth, y_smooth, color='red', lw=3, label='Relación cuadrática real')
    plt.title('Datos con Relación Cuadrática y Error Aleatorio')
    plt.xlabel('Variable Independiente (x)')
    plt.ylabel('Variable Dependiente (y)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.show()

    return df

df_lineal= relacion_lineal()
df_cuadratica = relacion_cuadratica()

df = df_lineal._append(df_cuadratica)
df.to_excel('./resultados/regresion.xlsx')