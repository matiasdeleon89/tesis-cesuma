# Conclusiones · 10 Utilidad operativa (Objetivo 5)

Notebook: `notebooks/10_utilidad_operativa.ipynb` · 334 jornadas de prueba · 95 circuitos.

## Cobertura media diaria (% de las solicitudes del día en los k circuitos priorizados)

| Criterio | k = 10 (10 %) | k = 19 (20 %) | k = 29 (30 %) |
|---|---:|---:|---:|
| Azar (k/N) | 10,5 | 20,0 | 30,5 |
| Criterio histórico (promedio 2023-2025) | 21,2 | 35,6 | 49,0 |
| Baseline estacional | 21,3 | 36,1 | 49,3 |
| Regresión de conteo | 23,8 | 38,9 | 52,5 |
| Random forest | 23,8 | 38,8 | 52,5 |
| **Gradient boosting** | **23,8** | **38,9** | **52,5** |
| Oráculo (demanda observada) | 30,1 | 46,7 | 60,8 |

## Contraste: gradient boosting frente al criterio histórico

| k | Diferencia (puntos) | Días en que el modelo gana | Wilcoxon r | p (Holm) | Diebold-Mariano p (Holm) |
|---|---:|---:|---:|---|---|
| 10 % | +2,6 | 78 % | 0,64 | < 0,001 | < 0,001 |
| 20 % | +3,3 | 83 % | 0,71 | < 0,001 | < 0,001 |
| 30 % | +3,4 | 84 % | 0,74 | < 0,001 | < 0,001 |

- El modelo recorre cerca del **29 % de la brecha** entre el criterio histórico y el máximo alcanzable (oráculo).
- La ventaja crece en los períodos de cambio. En noviembre de 2026 el criterio histórico cae a una cobertura del 26-28 % con k = 19, mientras el modelo se mantiene entre el 35 % y el 38 %.

## Conclusión

- Priorizar el 20 % de los circuitos con mayor demanda estimada cubre en promedio el **38,9 %** de las solicitudes del día, frente al 35,6 % del criterio histórico. Son **3,3 puntos más**, una diferencia significativa y con efecto grande.
- Esa ganancia **no es exclusiva de los ensembles**: la regresión de conteo logra la misma cobertura. El valor operativo está en usar el historial reciente, no en el algoritmo.
- La cobertura se refiere a la **demanda registrada**, no a la necesidad de limpieza (sesgo de reporte, apartado 2.2.6). Es utilidad potencial simulada, no una mejora demostrada en la operación.
