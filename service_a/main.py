from fastapi import FastAPI
import httpx

app = FastAPI(title="Servicio A")

@app.get("/")
def root():
    return {"servicio": "A", "status": "activo", "version": "1.0"}

@app.get("/health")
def health():
    return {"status": "ok", "servicio": "A"}

@app.get("/info")
def info():
    return {
        "nombre": "Servicio A",
        "descripcion": "Microservicio principal — Lab 04 CUC",
        "endpoints": ["/", "/health", "/info", "/llamar-b"]
    }

@app.get("/llamar-b")
async def llamar_b():
    """Llama al Servicio B y retorna su respuesta."""
    async with httpx.AsyncClient() as client:
        resp = await client.get("http://service_b:8001/health")
        return {
            "desde": "Servicio A",
            "respuesta_servicio_b": resp.json()
        }
