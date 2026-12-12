# Conclusiones · Modelo 4: gradient boosting (pérdida de Poisson)

Notebook: `notebooks/07_gradient_boosting.ipynb`

## Selección de hiperparámetros (12 configuraciones con detención temprana en validación)

- Configuración elegida: **tasa de aprendizaje 0,03, 15 hojas por árbol, regularización L2 = 1 y 223 iteraciones**.
- Las cuatro mejores configuraciones quedan a menos de 0,001 de MAE entre sí. Los árboles chicos (15-31 hojas) funcionan mejor que los de 63.
- La detención temprana fue relevante: sin ella, el MAE de la última iteración era de 1 % a 3 % peor.

## Desempeño

| Conjunto | MAE | RMSE |
|---|---:|---:|
| Validación 2025 | **6,849** | 11,257 |
| Prueba 2026 | **7,036** | **11,790** |

- Es el **modelo con menor MAE** en validación y en prueba.
- Frente al baseline: **−21,3 % de MAE** y **−23,8 % de RMSE**, una mejora significativa en las tres pruebas.
- Frente a la regresión de conteo: **−0,77 % de MAE** (0,055 solicitudes por circuito y día) y un RMSE prácticamente igual (11,790 contra 11,767).
  - Wilcoxon por circuito-día: significativo tras Holm (p = 0,023), pero con efecto despreciable (r = 0,013).
  - Wilcoxon por circuito: no significativo tras Holm (p = 0,053). Mejora en 49 de 95 circuitos, apenas la mitad.
  - Diebold-Mariano diario: no significativo (p ajustado = 0,125).
- Frente al random forest: mejor en las tres pruebas (por circuito, mejor en 85 de 95 circuitos).

## Conclusión

El gradient boosting con pérdida de Poisson es el modelo de mejor desempeño y se usa en los objetivos 4 y 5. Su ventaja sobre la regresión binomial negativa es **estadísticamente frágil y sin relevancia práctica**: menos de una décima de solicitud por circuito y día. Es lo que advirtió el tutor: tener un error menor no es lo mismo que tener respaldo estadístico.
