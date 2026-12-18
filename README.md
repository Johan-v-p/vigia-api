<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Johan-v-p/vigia-api/main/docs/banner-tinta.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Johan-v-p/vigia-api/main/docs/banner-papel.svg">
  <img alt="Vigía: Monitor de salud de servicios web." src="https://raw.githubusercontent.com/Johan-v-p/vigia-api/main/docs/banner-tinta.svg" width="100%">
</picture>

# Vigía

Vigía es un monitor de salud de servicios web: vigila tus URLs cada cierto tiempo, guarda el historial de cada chequeo y te avisa cuando un servicio cae o se recupera.
Es una API construida con FastAPI, pensada como proyecto de aprendizaje de backend y DevOps.

## Estado

🚧 En construcción. Voy en el **Hito 1 de 12**.

**Hoy funciona:** una API mínima con un endpoint `GET /health` que responde que el servicio está vivo.

## Stack

- Python 3.13
- FastAPI
- Uvicorn
- uv (gestor de paquetes y entornos)
- Git y GitHub

## Cómo ejecutarlo

Requisitos: tener `uv` y Git instalados.

```bash
git clone https://github.com/johan-v-p/vigia-api.git
cd vigia-api
uv sync
uv run uvicorn vigia.main:app --reload
```

Probarlo (en otra terminal):

```bash
curl http://127.0.0.1:8000/health
```

La documentación interactiva se genera sola en http://127.0.0.1:8000/docs

## Hoja de ruta

- [x] Hito 1: API mínima con `/health` y estructura por capas
- [ ] Hito 2: CRUD de monitores en memoria
- [ ] Hito 3: PostgreSQL con SQLAlchemy y Alembic
- [ ] Hito 4: ejecutar un chequeo HTTP y guardar el resultado
- [ ] Hito 5: chequeos periódicos con un worker
- [ ] Hito 6: incidentes (caído tras N fallos, recuperado)
- [ ] Hito 7: autenticación con JWT
- [ ] Hito 8: alertas por webhook
- [ ] Hito 9: estadísticas de disponibilidad
- [ ] Hito 10: Docker Compose y despliegue en servidor propio (homelab)
- [ ] Hito 11: tests con pytest y CI con GitHub Actions
- [ ] Hito 12: logs estructurados y métricas