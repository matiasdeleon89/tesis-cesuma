# Conclusiones · Modelo 3: random forest

Notebook: `notebooks/06_random_forest.ipynb`

## Selección de hiperparámetros (18 configuraciones, MAE en validación 2025)

- Configuración elegida: **600 árboles, 66 % de los predictores por división y hojas de al menos 20 observaciones**.
- La grilla es muy plana: el MAE va de 6,953 a 7,024. El parámetro que más importa es el tamaño mínimo de hoja (con 5, el modelo sobreajusta). El número de árboles casi no cambia el resultado.

## Desempeño

| Conjunto | MAE | RMSE |
|---|---:|---:|
| Validación 2025 | 6,953 | 11,417 |
| Prueba 2026 | **7,220** | **12,121** |

- Frente al baseline: **−19,3 % de MAE** y **−21,7 % de RMSE**. La mejora es significativa en las tres pruebas (Wilcoxon por circuito-día r = 0,21; por circuito los 95 circuitos mejoran; Diebold-Mariano p < 0,001).
- Frente a la regresión de conteo es **peor**: +1,8 % de MAE y +3,0 % de RMSE. Con el conteo empataban en validación (6,953 contra 6,947), pero en la prueba el random forest perdió más.
- La degradación entre validación y prueba (+0,27) es mayor que en los otros modelos. Se explica por la **compresión de las predicciones altas**: el random forest promedia hojas y no extrapola. Su predicción máxima en la prueba fue 96,9, contra 134,3 de la regresión de conteo. En los 850 pares circuito-día con 60 o más solicitudes subestimó en promedio 42,0, frente a 36,6 del conteo y 40,7 del gradient boosting. En los días de demanda habitual (menos de 60) los tres quedan prácticamente empatados (MAE de 6,10 a 6,25).
- Mejora al baseline en los 95 circuitos, pero a la regresión de conteo solo en 21 de 95.
- Por importancia de impureza (solo como referencia), dominan la media de 7 días, el rezago de 1 día y la media de 14 días.

## Conclusión

El random forest mejora claramente a la regla estacional, pero **no aporta ganancia sobre una binomial negativa bien especificada** con los mismos predictores. Para este problema la flexibilidad de los árboles no compensa la incapacidad de extrapolar ni la falta de una pérdida adecuada a conteos.
