# Conclusiones · 11 Circuitos con actividad discontinua en 2026 (análisis aparte)

Notebook: `notebooks/11_circuitos_discontinuos.ipynb` · 7 circuitos (A103, A104, A118, A119, D121, E116, G102) · 2.338 pares circuito-día.

| Modelo | MAE | RMSE | Media estimada | Media observada |
|---|---:|---:|---:|---:|
| Baseline estacional | 5,431 | 7,812 | 5,95 | 2,14 |
| Regresión de conteo | **1,879** | **3,781** | 2,86 | 2,14 |
| Random forest | 2,063 | 3,971 | 3,04 | 2,14 |
| Gradient boosting | 2,181 | 3,838 | 3,20 | 2,14 |

| Tramo | Baseline | Conteo | RF | GB | Media obs. |
|---|---:|---:|---:|---:|---:|
| Antes del primer mes sin solicitudes | 4,441 | 3,392 | 3,529 | 3,445 | 5,54 |
| Desde el primer mes sin solicitudes | 6,052 | 0,931 | 1,143 | 1,389 | 0,00 |

- Ante un **cambio estructural** (sin solicitudes desde mayo de 2026 en seis circuitos y desde julio en D121), el baseline sigue prediciendo el promedio histórico, unas 6 solicitudes diarias, y su error es entre 4,4 y 6,5 veces mayor que el de los modelos con rezagos.
- Los modelos con rezagos se adaptan porque sus predictores reflejan la caída. En ese tramo la regresión de conteo tiene el menor error (0,93).
- Los modelos se entrenaron sin estos circuitos y sin identificador de circuito, así que la prueba es fuera de muestra en sentido estricto.

## Conclusión

El retiro de contenedores (programa «hogares sustentables») hace inviable cualquier planificación basada en promedios fijos. Los modelos con historial reciente se adaptan solos. La ventaja de las alternativas entrenadas sobre el baseline se amplifica en escenarios de transformación del servicio, y otra vez la regresión de conteo no queda por detrás de los ensembles.
