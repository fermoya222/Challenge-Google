from fastapi import FastAPI
from pydantic import BaseModel
import time
import os
import sys

# Agregamos la carpeta 'model' al path para poder importar la lógica
sys.path.append(os.path.join(os.path.dirname(__file__), '..')) 
from model.model_logic import predict 

# ----------------------------------------------------
# DEFINICIÓN DEL ESQUEMA DE DATOS (Pydantic)
# ----------------------------------------------------
class QueryInput(BaseModel):
    prompt: str

# ----------------------------------------------------
# CONFIGURACIÓN DEL AGENTE (FASTAPI)
# ----------------------------------------------------
app = FastAPI(title="Agente de IA Explicable en Kubernetes")

# Variables Globales para Métricas
REQUEST_COUNT = 0
TOTAL_INFERENCE_TIME = 0

@app.get("/")
def read_root():
    return {"status": "Agente de IA Operativo", "model_version": "Regresión Logística v1.0"}

@app.post("/query")
def process_query(data: QueryInput):
    """
    POST /query: Recibe una consulta en lenguaje natural y devuelve una respuesta razonada.
    """
    global REQUEST_COUNT, TOTAL_INFERENCE_TIME
    start_time = time.time()
    
    # 1. Ejecutar el Modelo Matemático
    # prediction: 0 o 1
    # justification: Texto detallado del cálculo
    # probability: Valor decimal (0 a 1)
    prediction, justification, probability = predict(data.prompt)
    
    # 2. Registrar Métricas
    inference_time = time.time() - start_time
    REQUEST_COUNT += 1
    TOTAL_INFERENCE_TIME += inference_time
    
    # 3. Generar Respuesta Contextual
    status_text = "ALTA PRIORIDAD" if prediction == 1 else "BAJA PRIORIDAD"
    
    print(f"LOG: Request '{data.prompt[:30]}...' processed. Result: {status_text} (Prob: {probability:.4f})")

    return {
        "status": "success",
        "prediction": prediction,
        "classification": status_text,
        "probability": f"{probability:.4f}",
        "justification_model": justification,
        "metrics": {
            "inference_time_s": f"{inference_time:.4f}"
        }
    }

@app.get("/metrics")
def get_metrics():
    """
    GET /metrics: Devuelve logs y métricas básicas.
    """
    global REQUEST_COUNT, TOTAL_INFERENCE_TIME
    
    if REQUEST_COUNT == 0:
        avg_time = 0
    else:
        avg_time = TOTAL_INFERENCE_TIME / REQUEST_COUNT
        
    return {
        "status": "metrics_report",
        "total_requests": REQUEST_COUNT,
        "total_inference_time_s": f"{TOTAL_INFERENCE_TIME:.4f}",
        "average_inference_time_s": f"{avg_time:.4f}",
        "log_message": "Métricas calculadas en tiempo real por el agente."
    }