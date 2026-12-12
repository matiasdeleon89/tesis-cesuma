# Conclusiones · 03 Conjunto de trabajo circuito-día (Objetivo 2)

Notebook: `notebooks/03_dataset_circuito_dia.ipynb`

## Resultados

- Grilla completa de 95 circuitos por 1.430 días, con ceros explícitos. Se descartaron los primeros 28 días de 2023 por falta de historial, y quedan **133.190 observaciones**.
- **Predictores (25 columnas):** rezagos de 1, 7, 14 y 28 días; medias de 7, 14 y 28 días previos; día de la semana (6 indicadoras); mes (11 indicadoras); feriado.
- **Feriados:** se usaron 71 fechas, entre no laborables, laborables, Carnaval y Semana de Turismo. La librería `holidays`, por defecto, solo trae los 5 no laborables, así que se combinaron las categorías `public` y `bank`.
- **División cronológica:**

| Tramo | Período | Observaciones | Solicitudes | Media y |
|---|---|---:|---:|---:|
| Entrenamiento | 29/01/2023 – 31/12/2024 | 66.785 | 847.760 | 12,69 |
| Validación | 2025 | 34.675 | 488.820 | 14,10 |
| Prueba | 01/01 – 30/11/2026 | 31.730 | 499.196 | 15,73 |

- **Pruebas contra la fuga de información superadas:**
  - Prueba A: 2.000 observaciones recalculadas desde la serie cruda coinciden en los 7 predictores numéricos.
  - Prueba B: alterar la demanda del día *t* no cambia los predictores de *t* y sí los de *t+1*.
- El rezago de 1 día (r = 0,64) y la media de 7 días (r = 0,64) son los predictores más correlacionados con la demanda.

## Observación

La media de la variable dependiente sube de un tramo a otro (12,7 → 14,1 → 15,7). Los modelos que usan solo promedios históricos tenderán a subestimar en la prueba.
