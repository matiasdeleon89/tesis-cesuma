# Conclusiones · Modelo 2: regresión de conteo

Notebook: `notebooks/05_regresion_conteo.ipynb`

## Selección del modelo

- **Sobredispersión confirmada** con la prueba de Cameron y Trivedi: α = 0,44 (E1) y 0,31 (E2), ambos con p < 0,001. La dispersión de Pearson del Poisson fue de 5,3 a 7,0. Según la regla del apartado 3.6 se adoptó la **binomial negativa (NB2)**.

| Familia | Especificación | AIC | MAE valid. | RMSE valid. |
|---|---|---:|---:|---:|
| Poisson | E1 (escala original) | 685.376 | 7,750 | 13,520 |
| Poisson | E2 (log 1+x) | 580.715 | 6,890 | 11,352 |
| Binomial negativa | E1 | 432.069 | 10,540 | 64,388 |
| Binomial negativa | **E2** | **416.417** | **6,947** | **11,430** |

- La especificación **E2** (rezagos y medias en logaritmo) fue mejor por AIC y por MAE. Con E1, el enlace logarítmico aplicado a conteos en escala original genera predicciones explosivas: hasta 8.173 solicitudes en un día de validación.
- **Transparencia:** la Poisson E2 tuvo un MAE de validación apenas menor (6,890 frente a 6,947). Se mantuvo la binomial negativa porque así lo define el capítulo 3 ante sobredispersión, y la diferencia es de 0,06 solicitudes.

## Desempeño final (ajuste 2023-2025)

| Conjunto | MAE | RMSE |
|---|---:|---:|
| Validación 2025 | 6,947 | 11,430 |
| Prueba 2026 | **7,090** | **11,767** |

Frente al baseline: **−20,7 % de MAE** y **−23,9 % de RMSE**. La media estimada (15,54) acompaña a la observada (15,73), así que corrige el sesgo de nivel del baseline.

## Lectura de coeficientes (razones de tasas, modelo final)

- Los coeficientes más grandes son del **rezago de 1 día** (RT = 1,34 por unidad de log(1+x)) y la **media de 7 días** (RT = 1,37). La demanda reciente es la información más relevante.
- **Día de la semana:** respecto del lunes, el sábado tiene 43 % menos demanda esperada (RT = 0,57), el domingo 35 % menos y el viernes 30 % menos.
- **Feriado:** 25 % menos demanda esperada (RT = 0,75).
- **Mes:** octubre (1,19), diciembre (1,18), febrero (1,14) y marzo (1,13) quedan por encima de enero, controlando el historial reciente.
- α final = 0,338.

## Conclusión

La binomial negativa con predictores en logaritmo es una referencia estadística sólida e interpretable. Captura la persistencia de la demanda y el calendario, y ya mejora claramente al baseline. Las hipótesis se contrastan contra este modelo: los ensembles tienen que superar un modelo que ya usa la misma información.
