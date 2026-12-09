# Mini BloomAlert 
Consulta la temperatura superficial del mar (SST) de Monterey y San pedro y calcula si el riesgo es normal o elevado.

## Instalar

cd mini-bloom-alert
uv sync

## Correr 

uv run python -m bloom

## Testear 

uv run pytest

## calidad de codigo

uv run ruff format --check
uv run ruff check