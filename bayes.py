import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats
import pandas as pd
from datetime import datetime
import os



def experimento_moneda_trucada(n_lanzamientos=100, probabilidad_cara=0.7):
    """
    Simula lanzamientos de una moneda trucada
    """
    return np.random.binomial(1, probabilidad_cara, n_lanzamientos)

def distribucion_posteriori_beta(resultados, alpha_prior=1, beta_prior=1):
    """
    Calcula la distribución posteriori usando conjugación Beta-Binomial
    """
    n_caras = np.sum(resultados)
    n_cruces = len(resultados) - n_caras
    
    alpha_posterior = alpha_prior + n_caras
    beta_posterior = beta_prior + n_cruces
    
    return alpha_posterior, beta_posterior

def guardar_distribuciones_csv(alpha_prior, beta_prior, alpha_post, beta_post, 
                              n_caras, n_total, probabilidad_real=None, n_puntos=1000):
    """
    Guarda las distribuciones en un CSV para Power BI
    """
    # Crear valores de theta (probabilidad) de 0 a 1
    theta = np.linspace(0, 1, n_puntos)
    
    # Calcular densidades de probabilidad
    prior_density = stats.beta.pdf(theta, alpha_prior, beta_prior)
    posterior_density = stats.beta.pdf(theta, alpha_post, beta_post)
    

    # Estadísticas resumen
    media_post = alpha_post / (alpha_post + beta_post)
    ic_95_inf = stats.beta.ppf(0.025, alpha_post, beta_post)
    ic_95_sup = stats.beta.ppf(0.975, alpha_post, beta_post)

    # Crear DataFrame con todas las distribuciones
    df = pd.DataFrame({
        'theta': theta,
        'prior_density': prior_density,
        'posterior_density': posterior_density,
        'diferencia': posterior_density - prior_density
    })

        # Agregar metadatos como columnas adicionales
    df['alpha_prior'] = alpha_prior
    df['beta_prior'] = beta_prior
    df['alpha_posterior'] = alpha_post
    df['beta_posterior'] = beta_post
    df['n_caras'] = n_caras
    df['n_total'] = n_total
    df['proporcion_observada'] = n_caras / n_total
    df['probabilidad_real'] = probabilidad_real if probabilidad_real else np.nan
    df['ic_95_inf'] = ic_95_inf
    df['ic_95_sup'] = ic_95_sup
    df['fecha_generacion'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    return df

# Parámetros del experimento
n_lanzamientos = 100
prob_real = 0.9
alpha_prior = 2
beta_prior = 2


# 1. Simular experimento
resultados = experimento_moneda_trucada(n_lanzamientos, prob_real)
n_caras = np.sum(resultados)
proporcion_obs = n_caras / n_lanzamientos

print("Resultados del experimento:")
print(f"Caras observadas: {n_caras}/{n_lanzamientos} = {proporcion_obs:.3f}")

# 2. Calcular posteriori
alpha_post, beta_post = distribucion_posteriori_beta(resultados, alpha_prior, beta_prior)

print(f"\nDistribución posteriori: Beta({alpha_post}, {beta_post})")

# 3. Crear DataFrame con las distribuciones
df_distribuciones = guardar_distribuciones_csv(
    alpha_prior, beta_prior, alpha_post, beta_post,
    n_caras, n_lanzamientos, prob_real
)

# 4. Guardar en Excel

# Crear directorio si no existe
os.makedirs('resultados', exist_ok=True)
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
nombre_archivo = f"resultados/Bayes.xlsx"

df_distribuciones.to_excel(nombre_archivo)

print(f"\n Datos guardados en: {nombre_archivo}")
print(f" Total de puntos: {len(df_distribuciones)}")
print(f" Columnas: {list(df_distribuciones.columns)}")

# 5. Mostrar primeras filas
print("\n=== PRIMERAS FILAS DEL DATAFRAME ===")
print(df_distribuciones.head())

# 6. Gráfico rápido de verificación
print("\n=== GRÁFICO DE VERIFICACIÓN ===")
plt.figure(figsize=(10, 6))
plt.plot(df_distribuciones['theta'], df_distribuciones['prior_density'], 
         'r--', label='Prior', linewidth=2)
plt.plot(df_distribuciones['theta'], df_distribuciones['posterior_density'], 
         'b-', label='Posterior', linewidth=2)
plt.axvline(prob_real, color='g', linestyle=':', label='Prob real')
plt.axvline(proporcion_obs, color='orange', linestyle='--', label='Observado')
plt.xlabel('Probabilidad de cara (θ)')
plt.ylabel('Densidad de probabilidad')
plt.legend()
plt.title('Distribuciones Prior y Posteriori')
plt.grid(True, alpha=0.3)
plt.show()

# 7. Estadísticas resumen
media_post = alpha_post / (alpha_post + beta_post)
ic_95_inf = stats.beta.ppf(0.025, alpha_post, beta_post)
ic_95_sup = stats.beta.ppf(0.975, alpha_post, beta_post)

print("\n=== ESTADÍSTICAS RESUMEN ===")
print(f"Media posteriori: {media_post:.4f}")
print(f"Intervalo de credibilidad 95%: [{ic_95_inf:.4f}, {ic_95_sup:.4f}]")
print(f"Ancho del intervalo: {ic_95_sup - ic_95_inf:.4f}")