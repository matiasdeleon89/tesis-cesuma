# Conclusiones · 08 Comparación estadística (Objetivo 3 e hipótesis)

Notebook: `notebooks/08_comparacion_estadistica.ipynb` · Prueba: 31.730 pares circuito-día (95 circuitos, 1/1 a 30/11/2026).

## Error de los cuatro modelos

| Modelo | MAE valid. | MAE prueba | RMSE prueba | Δ MAE vs baseline | Δ MAE vs conteo |
|---|---:|---:|---:|---:|---:|
| Baseline estacional | 8,392 | 8,945 | 15,471 | — | +26,2 % |
| Regresión de conteo (BN) | 6,947 | 7,090 | 11,767 | −20,7 % | — |
| Random forest | 6,953 | 7,220 | 12,121 | −19,3 % | +1,8 % |
| Gradient boosting | 6,849 | **7,036** | 11,790 | **−21,3 %** | **−0,8 %** |

- La mejora frente al baseline se repite en los tres estratos de volumen (bajo, medio y alto), entre 17 % y 23 %, y en los 11 meses. El mayor salto ocurre en noviembre de 2026 (pico de demanda), donde el baseline duplica el MAE de los demás.
- Los tres modelos entrenados son casi indistinguibles mes a mes.
- En la demanda excepcional (60 o más solicitudes, 850 pares) todos subestiman fuertemente. La regresión de conteo es la que menos subestima (−36,6, contra −40,7 del gradient boosting y −42,0 del random forest).

## Pruebas estadísticas (unilaterales, ajuste de Holm, α = 0,05)

| Comparación | Wilcoxon circuito-día | r | Wilcoxon por circuito | Diebold-Mariano diario |
|---|---|---:|---|---|
| RF < Conteo | p_Holm = 1,000 ✗ | 0,042 (a favor del conteo) | p_Holm = 1,000 ✗ | p_Holm = 0,997 ✗ |
| RF < Baseline | p < 0,001 ✓ | 0,212 | p < 0,001 ✓ (95/95) | p < 0,001 ✓ |
| GB < Conteo | p_Holm = 0,023 ✓ | 0,013 | p_Holm = 0,053 ✗ (49/95) | p_Holm = 0,125 ✗ |
| GB < Baseline | p < 0,001 ✓ | 0,233 | p < 0,001 ✓ (95/95) | p < 0,001 ✓ |

- El MAE diario tiene autocorrelación de orden 1 alta (entre 0,67 y 0,79 según el modelo), lo que confirma la preocupación del tutor sobre la dependencia temporal de los errores. Por eso el resultado de Diebold-Mariano con varianza HAC es el más conservador.

## Decisión sobre la hipótesis (regla del apartado 3.7)

| | circuito-día | por circuito |
|---|---|---|
| Random forest | ✗ | ✗ |
| Gradient boosting | ✓ | ✗ |

**→ Se confirma parcialmente la hipótesis.**

- **Confirmado con solidez:** los ensembles de árboles predicen mejor que el baseline estacional, con efectos medianos (r ≈ 0,2 por observación y r = 0,87 por circuito).
- **No confirmado:** que los ensembles superen a la regresión de conteo. El random forest es peor. El gradient boosting tiene una ventaja mínima (0,8 %) que solo resulta significativa con la prueba más permisiva y no resiste ni el análisis por circuito ni la corrección por autocorrelación.

## Lectura de fondo

La ganancia predictiva no viene del algoritmo sino de **la información**: pasar de un promedio fijo a predictores con la demanda reciente reduce el error en un 20 %, y esa ganancia ya la capta un modelo lineal generalizado bien especificado. Coincide con la advertencia de Januschowski et al. (2022): la ventaja de los árboles no es universal y depende de las características de los datos. Aquí el notebook 09 muestra que el efecto de los predictores principales es monótono y casi lineal en escala logarítmica, que es justamente la forma que asume la binomial negativa con predictores en logaritmo. Le queda poco a los árboles por capturar.
