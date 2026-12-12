# Conclusiones finales del trabajo empírico

Síntesis de los notebooks 01 a 11. El detalle de cada etapa está en `resultados/<etapa>/conclusiones.md`.

## Respuesta a la pregunta central

> ¿En qué medida los modelos de machine learning mejoran la precisión […] frente a modelos estadísticos de conteo y a un baseline estacional?

- **Frente al baseline estacional, mucho:** reducen el MAE entre 19 % (random forest) y 21 % (gradient boosting), con significación robusta en las tres pruebas y en los 95 circuitos.
- **Frente a la regresión de conteo, prácticamente nada:** el mejor ensemble (gradient boosting) reduce el MAE en 0,8 %, es decir 0,055 solicitudes por circuito y día, con igual RMSE. El random forest es 1,8 % peor.
- **Hipótesis: confirmada parcialmente**, según la regla fijada de antemano en el apartado 3.7.

## Por objetivo específico

| Objetivo | Resultado principal |
|---|---|
| 1. Describir la demanda | 2,77 M solicitudes válidas. Fuerte estacionalidad semanal (lunes +30 %, sábado −29 %) y anual (picos en marzo, noviembre y diciembre). Alta concentración territorial: el 20 % de los circuitos reúne el 42 % de la demanda. Sobredispersión en el 100 % de los circuitos. |
| 2. Construir el conjunto circuito-día | 95 circuitos y 133.190 observaciones, con pruebas automáticas contra fuga superadas. Los registros de inspección («Zona limpia», cerca del 60 % de lo publicado en 2026) y la recodificación de los circuitos de los municipios CH y B son los hallazgos de calidad de datos más relevantes. |
| 3. Comparar modelos | Gradient boosting 7,04 < Conteo BN 7,09 < Random forest 7,22 < Baseline 8,95 (MAE). La diferencia entre los tres primeros no tiene relevancia práctica. |
| 4. Variables relevantes | Rezago de 1 día, media de 7 días, día de la semana y media de 14 días, que concentran el 76 % de la contribución SHAP. El efecto es monótono y lineal en escala logarítmica. |
| 5. Utilidad operativa | Priorizar el 20 % de los circuitos con mayor demanda estimada cubre el 38,9 % de las solicitudes del día, frente al 35,6 % del criterio histórico (+3,3 puntos, p < 0,001). Se captura cerca del 29 % de la brecha hasta el máximo posible. Todos los modelos entrenados logran lo mismo. |

## Ideas fuerza para los capítulos 4 y 5

1. **La información pesa más que el algoritmo.** El salto de precisión se obtiene al incorporar la demanda reciente del circuito, no al pasar de un GLM a árboles.
2. **Hay una razón estructural para el empate.** La relación dominante es de persistencia, monótona y log-lineal, lo que favorece a la binomial negativa con predictores en logaritmo. Es coherente con Januschowski et al. (2022) y Makridakis et al. (2022): la ventaja del aprendizaje automático depende de los datos, y aquí son pocos predictores y muy informativos.
3. **Menor error no es lo mismo que respaldo estadístico.** Es lo que pidió el tutor: la ventaja del gradient boosting solo aparece con la prueba más permisiva y no resiste la autocorrelación (Diebold-Mariano) ni el análisis por circuito.
4. **Recomendación práctica:** para la Intendencia, una binomial negativa (transparente, con coeficientes interpretables y fácil de mantener) rinde lo mismo que un ensemble. Lo crítico es la tubería de datos: separar las inspecciones y mantener una codificación de circuitos estable.
5. **Robustez ante cambios del servicio:** en los circuitos afectados por el retiro de contenedores, los modelos con historial reciente se adaptan; el baseline queda inutilizable.

## Limitaciones a declarar

- Cubre 95 circuitos (66,8 % de la demanda). Los municipios CH y la mayor parte de B quedan fuera por la recodificación de circuitos.
- Se predice demanda registrada, no necesidad real de limpieza (sesgo de reporte).
- Hay un solo período de prueba (2026) y un horizonte de un día. No se usaron variables externas como clima o eventos.
- La utilidad operativa es simulada, no implementada.
- Las demandas excepcionales (60 o más solicitudes) se subestiman fuertemente con todos los modelos.

## Cambios respecto del capítulo 3 que conviene reflejar en el texto

1. **Feriados:** se usaron feriados no laborables y laborables, incluidos Carnaval y Turismo (71 fechas), porque la librería solo devuelve por defecto los 5 no laborables.
2. **Prueba complementaria:** se agregó Diebold-Mariano con varianza HAC sobre el MAE diario, para atender la observación del tutor sobre la dependencia temporal de los errores.
3. **Especificación del conteo:** se eligió la binomial negativa con log(1 + x) en los predictores numéricos.
4. **Período de prueba:** fecha de corte 30/11/2026, con prueba de enero a noviembre de 2026.
5. **Fuente de los datos:** los archivos se descargaron el 8/12/2026 y la huella SHA-256 está en `resultados/01_depuracion/huellas_sha256.csv`.
