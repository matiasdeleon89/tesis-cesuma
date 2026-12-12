# Conclusiones · Modelo 1: baseline estacional

Notebook: `notebooks/04_baseline_estacional.ipynb`

## Resultados

| Conjunto | MAE | RMSE | Media observada | Media estimada |
|---|---:|---:|---:|---:|
| Validación 2025 (ajuste 2023-24) | 8,392 | 13,594 | 14,10 | 12,69 |
| Prueba 2026 (ajuste 2023-25) | **8,945** | **15,471** | 15,73 | 13,16 |

- Subestima sistemáticamente el nivel: en promedio predice 13,2 solicitudes por circuito y día cuando se observaron 15,7.
- El sesgo mensual va de −18,2 en noviembre de 2026 (pico de demanda) a +3,2 en julio. Un promedio fijo por día de la semana no reacciona a los cambios de nivel ni a los picos estacionales.

## Conclusión

Es una referencia razonable: con una regla de planilla de cálculo comete un error medio de unas 9 solicitudes por circuito y día. Su debilidad es no incorporar información reciente. Cualquier modelo que use rezagos debería mejorarlo sobre todo en los meses de cambio de nivel (marzo-abril y noviembre de 2026). Es la vara contra la que se mide la reducción porcentual del error.
