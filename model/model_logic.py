import numpy as np
import random

# Pesos (W) y Sesgo (b) del Modelo de Regresión Logística.
# Estos valores son pre-entrenados para dar alta prioridad a textos con riesgo.
# [Peso para la palabra 'urgente', Peso para 'problema', Peso para 'fallo']
WEIGHTS = np.array([2.5, 1.8, 1.5]) 
BIAS = -3.0 # Sesgo negativo para que la probabilidad sea baja por defecto.

# Palabras clave que el modelo detectará (nuestras "características" o "features")
KEYWORDS = ["urgente", "problema", "fallo"]


def sigmoid(z):
    """Implementa la función Sigmoide: sigma(z) = 1 / (1 + e^(-z))"""
    return 1 / (1 + np.exp(-z))


def featurize(text_input):
    """
    Función de extracción de características: 
    Convierte el texto en un vector binario (1 si la palabra clave existe, 0 si no).
    """
    text = text_input.lower()
    features = []
    for keyword in KEYWORDS:
        # Crea un vector de 1s y 0s
        features.append(1 if keyword in text else 0)
    return np.array(features)


def predict(text_input):
    """
    Función principal de predicción: calcula la probabilidad y clasifica.
    """
    # 1. Extracción de Características
    x = featurize(text_input)
    
    # 2. Cálculo de la Puntuación Lineal (z)
    # z = (W * x) + b
    z = np.dot(WEIGHTS, x) + BIAS
    
    # 3. Cálculo de la Probabilidad (P)
    probability = sigmoid(z)
    
    # 4. Clasificación Binaria (Umbral: 0.5)
    prediction = 1 if probability >= 0.5 else 0
    
    # 5. Generación de Justificación
    justification = (
        f"Clasificación basada en Regresión Logística. Probabilidad: {probability:.4f}. "
        f"Características activadas (1): {KEYWORDS[x.tolist().index(1)] if 1 in x else 'Ninguna'}. "
        f"Puntuación Lineal (z): {z:.2f}."
    )
    
    return prediction, justification, probability