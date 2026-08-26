# LLM Output Guard

[English](README.md) | [Español](README.es.md)

Un validador estricto de contratos JSON para salidas de modelos de lenguaje. Puede quitar prosa envolvente, validar un subconjunto práctico de JSON Schema, rechazar campos inventados y devolver la ruta exacta de cada incumplimiento.

## Objetivos de diseño

- Se ejecuta localmente.
- Usa únicamente la biblioteca estándar de Python.
- No requiere cuenta, servicio externo ni API paga.
- Produce una salida determinista para la misma entrada.
- Declara sus límites en lugar de aparentar que demuestra más de lo que puede.

## Inicio rápido
```bash
python -m pip install -e .
llm-output-guard examples/output.txt examples/schema.json
```
## Límites
Las reparaciones formales nunca inventan valores faltantes. El validador admite intencionalmente un subconjunto acotado de JSON Schema documentado por el código fuente.
## Autor
Carlos Perasso
