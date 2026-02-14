# Picas y Filas

Juego de lógica y deducción donde debes adivinar un **número secreto** de 4 dígitos (0-9), todos distintos. En cada intento recibes dos pistas:

- **Fijas:** dígito correcto en la posición correcta.
- **Picas:** dígito correcto en posición incorrecta.

También conocido como Fijas y Picas o *Bulls and Cows*.

## Estructura del proyecto

```
PicasFilas/
├── src/
│   ├── __init__.py
│   └── utils.py      # generate_number, validate_num, compare_nums
├── tests/
│   └── test_utils.py
├── docs/
│   └── HU's.md       # Historias de usuario
├── Dockerfile
├── requirements.txt
└── README.md
```

## Requisitos

- Python 3.11 o superior

## Instalación local

```bash
pip install -r requirements.txt
```

## Ejecutar tests

```bash
python -m pytest tests/ -v
```

Con cobertura:

```bash
pytest tests/ -v --cov=src --cov-report=html
```

El reporte HTML se genera en `htmlcov/`.

## Docker

Construir la imagen:

```bash
docker build . -t picasfilas
```

Ejecutar los tests (el reporte de cobertura se genera dentro del contenedor):

```bash
docker run picasfilas
```

Ejecutar los tests y guardar el reporte de cobertura en la carpeta `htmlcov` del proyecto:

```bash
docker run -v ./htmlcov:/app/htmlcov picasfilas
```

Abre `htmlcov/index.html` para ver el reporte de cobertura.
