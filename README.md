# 🕸️ Web Scraper API

**API REST en FastAPI que extrae tablas HTML de cualquier página con Selenium (Chrome headless) y las devuelve como JSON validado con Pydantic.** Sirve para páginas que cargan sus datos con JavaScript, donde `requests` + BeautifulSoup no alcanza.

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-REST-009688?logo=fastapi&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-headless%20Chrome-43B02A?logo=selenium&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-ready-2496ED?logo=docker&logoColor=white)
![Tests](https://img.shields.io/badge/tests-pytest%20%C2%B7%206%20passing-brightgreen)

---

## Cómo funciona

```
GET /scrape?url=...  ──►  FastAPI  ──►  Selenium (Chrome headless)  ──►  filas <tr>/<td>
                                │
                                └──►  JSON validado (Pydantic)  ◄──  limpieza y estructura
```

1. El endpoint recibe la URL como parámetro.
2. Selenium abre la página en Chrome sin ventana (ejecutando su JavaScript) y recorre cada `<tr>` de las tablas.
3. Las filas de encabezado (sin `<td>`) se descartan, y el navegador se cierra siempre, incluso si la carga falla.
4. Las filas de dos columnas se convierten en pares `{key, value}` y la respuesta se valida con un modelo de Pydantic.
5. Los errores del scraper devuelven un `500` con el detalle; si falta la URL, un `422`.

### Ejemplo

```bash
curl "http://localhost:8000/scrape?url=https://ejemplo.com/tabla"
```

```json
{
  "data": [
    { "key": "Marca", "value": "Tesla" },
    { "key": "Modelo", "value": "Model 3" }
  ]
}
```

La documentación interactiva (Swagger) queda en `http://localhost:8000/docs`.

## Ejecutar

### Con Docker (recomendado)

La imagen ya trae Chromium y chromedriver:

```bash
docker build -t web-scraper-api .
docker run -p 8000:8000 web-scraper-api
```

### Local

Requiere Python 3.11+ y Google Chrome. Selenium descarga el driver correcto automáticamente.

```bash
git clone https://github.com/FerretoDev/web_scraper_api_visualization.git
cd web_scraper_api_visualization
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
fastapi dev app/main.py
```

## Pruebas

```bash
pytest
```

Las pruebas simulan el navegador con `unittest.mock`, así que corren sin Chrome ni internet. Cubren la extracción de filas, que el navegador se cierre ante errores, la validación de la URL y el manejo de errores del endpoint.

## Estructura

```
app/
├── main.py               # app FastAPI y ruta raíz
├── routes.py             # GET /scrape + modelos Pydantic de respuesta
├── scraping/
│   ├── scraper.py        # Selenium headless: extrae filas de tablas
│   └── data_cleaner.py   # utilidades de limpieza con pandas
└── utils/config.py
tests/                    # pruebas de API y scraper con mocks
Dockerfile                # imagen con Chromium + chromedriver
docs/                     # tutorial y enunciado del proyecto
```

## Autor

**Marcos Ferreto Estrada**, estudiante de Modelación Matemática en la Universidad de Costa Rica.
[ferreto.dev](https://ferreto.dev) · [GitHub](https://github.com/FerretoDev)
