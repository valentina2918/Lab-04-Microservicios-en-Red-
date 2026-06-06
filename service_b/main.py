from fastapi import FastAPI

app = FastAPI(title="Servicio B")

@app.get("/")
def root():
    return {"servicio": "B", "status": "activo", "version": "1.0"}

@app.get("/health")
def health():
    return {"status": "ok", "servicio": "B"}

@app.get("/info")
def info():
    return {
        "nombre": "Servicio B",
        "descripcion": "Microservicio secundario — Lab 04 CUC",
        "endpoints": ["/", "/health", "/info"]
    }

@app.get("/datos")
def datos():
    """Endpoint de datos que Service A puede consumir."""
    return {
        "registros": [
            {"id": 1, "valor": "Alpha"},
            {"id": 2, "valor": "Beta"},
            {"id": 3, "valor": "Gamma"}
        ],
        "total": 3
    }
