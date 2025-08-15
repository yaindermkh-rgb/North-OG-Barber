Puedes correr esta app en tu computadora o servidor que tenga **Python 3.8+** instalado.

**Pasos:**
1. Guarda este archivo como `north_og_barber_api.py`.
2. Instala las dependencias necesarias:
```bash
pip install fastapi uvicorn pydantic
```
3. En la terminal, ejecuta:
```bash
uvicorn north_og_barber_api:app --reload
```
4. Abre tu navegador y ve a:
- Documentación interactiva Swagger: `http://127.0.0.1:8000/docs`
- Documentación Redoc: `http://127.0.0.1:8000/redoc`

También puedes desplegarla en servicios como **Render**, **Railway**, **Heroku**, **Vercel (con serverless)** o un **VPS** para que esté disponible en internet las 24h.
