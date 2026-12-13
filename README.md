# mini-BloomAlert

Consulta la temperatura superficial del mar (SST) de Monterey y San Pedro y calcula si el riesgo es normal o elevado.

## Instalar

```
uv sync
```

## Correr

```
uv run python -m bloom
```

## Testear

```
uv run pytest
```

## Calidad de código

```
uv run ruff format --check
uv run ruff check
```