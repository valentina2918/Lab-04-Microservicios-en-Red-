# Lab 04 — Microservicios en Red con GitHub Codespaces

> **Asignatura:** Buenas Prácticas de Redes de Telecomunicaciones  
> **Docente:** Ing. Rodolfo J. Cañas C. — Universidad de la Costa (CUC)

## Cómo usar este template

1. Haz clic en **"Use this template"** → **"Open in a codespace"**
2. Espera a que el entorno cargue (~2 min)
3. En la terminal del Codespace ejecuta:

```bash
docker compose up --build -d
```

4. Verifica que los tres contenedores estén corriendo:

```bash
docker compose ps
```

## Endpoints disponibles

| Servicio | Puerto | URL en Codespace |
|---|---|---|
| Servicio A (FastAPI) | 8000 | Forwarded port 8000 |
| Servicio B (FastAPI) | 8001 | Forwarded port 8001 |
| Nginx (Proxy) | 80 | Forwarded port 80 |

## Comandos de verificación

```bash
# Verificar servicios individualmente
curl http://localhost:8000/health
curl http://localhost:8001/health

# Verificar comunicación entre servicios
curl http://localhost:8000/llamar-b

# Verificar Nginx como proxy
curl http://localhost/servicio-a/health
curl http://localhost/servicio-b/health

# Ver docs interactivos
# Abre en el browser: localhost:8000/docs y localhost:8001/docs
```

## Estructura del proyecto

```
├── .devcontainer/
│   └── devcontainer.json    # Config del Codespace
├── docker-compose.yml       # Orquestación de servicios
├── service_a/
│   ├── main.py              # FastAPI — Servicio A
│   ├── requirements.txt
│   └── Dockerfile
├── service_b/
│   ├── main.py              # FastAPI — Servicio B
│   ├── requirements.txt
│   └── Dockerfile
└── nginx/
    └── default.conf         # Reverse proxy config
```

## Entrega

Sube a Canvas un PDF con:
1. Captura de `docker compose ps` con 3 contenedores `Up`
2. Output de `curl http://localhost:8000/llamar-b` (Service A llamando a B)
3. Output de `curl http://localhost/servicio-a/health` (via Nginx)
4. Link a tu repositorio GitHub con el proyecto completo
