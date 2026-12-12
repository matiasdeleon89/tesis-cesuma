# Predicción de la demanda diaria de limpieza por circuito en Montevideo (2023-2026)

Código fuente y cuadernos de análisis de la tesis de Maestría en Inteligencia Artificial
(Universidad CESUMA) de Matías De León Scarone: *Evaluación comparativa de modelos para
predecir reclamos de limpieza en Montevideo*.

## Propósito

La investigación compara cuatro modelos para predecir el número diario de solicitudes
válidas de limpieza que recibe cada circuito de Montevideo a través del canal
"Montevideo más Verde en Línea":

1. un **baseline estacional** (promedio histórico del circuito por día de la semana);
2. una **regresión de conteo** (binomial negativa con rezagos y calendario);
3. un **random forest**;
4. un **gradient boosting** (pérdida de Poisson, detención temprana).

Todos usan los mismos predictores y se evalúan sobre el mismo período de prueba
(enero a noviembre de 2026). Además, se contrasta la hipótesis con pruebas de Wilcoxon y
Diebold-Mariano, se analiza la importancia de las variables (permutación y SHAP) y se
estima la utilidad operativa de priorizar circuitos según la demanda estimada.

El repositorio es material complementario de la tesis (Anexo 7.4): permite verificar el
procedimiento del Capítulo 3 y regenerar las tablas y figuras del Capítulo 4.

## Dependencias

- Python 3.12
- [uv](https://docs.astral.sh/uv/) para crear el entorno. Las versiones exactas de todas
  las bibliotecas quedan fijadas en `uv.lock`.

Bibliotecas principales (versiones usadas en la tesis):

| Biblioteca | Versión | Uso |
|---|---|---|
| pandas | 3.1.2 | Manipulación de datos |
| numpy | 2.5.5 | Cálculo numérico |
| statsmodels | 0.15.0 | Regresión de Poisson y binomial negativa |
| scikit-learn | 1.9.1 | Random forest, gradient boosting, permutación, métricas |
| scipy | 1.18.1 | Pruebas estadísticas |
| shap | 0.54.1 | Contribuciones de los predictores |
| holidays | 0.110 | Calendario de feriados de Uruguay |
| matplotlib | 3.11.2 | Figuras |

## Datos

Los datos **no se incluyen** en el repositorio. Los archivos superan el tamaño admitido por
GitHub y contienen la dirección y las coordenadas de cada incidente, que no se republican.

1. Descargar los archivos anuales del conjunto *Montevideo más verde en línea: solicitudes
   realizadas* (Intendencia de Montevideo) desde el Catálogo Nacional de Datos Abiertos:
   <https://catalogodatos.gub.uy/dataset/datos-historicos-de-limpieza-reportados-en-el-centro-operativo-de-montevideo>
2. Guardarlos en `datos/raw/` con estos nombres: `solicitudes_2023.csv`, `solicitudes_2024.csv`,
   `solicitudes_2025.csv` y `solicitudes_2026.csv`. En `datos/raw/metadatos.txt` se describen los campos.
3. Verificar las huellas SHA-256. El cuaderno 01 las calcula y las guarda en
   `resultados/01_depuracion/huellas_sha256.csv`. Estas son las de la descarga del 8/12/2026:

| Archivo | SHA-256 |
|---|---|
| solicitudes_2023.csv | `1def6881fec1df7a2b8edbc365a4b6bb5d551cf450285e577695c56bddce48a9` |
| solicitudes_2024.csv | `6e9a1b3ec914a4c0376791192b10de26027c936ee26e5825abc06c45987aadd0` |
| solicitudes_2025.csv | `4dbd8c01d401cb4a6ff1b0eea6eb489e882be08f217df0ae3b034e1b9b7e9f3e` |
| solicitudes_2026.csv | `f237351c2c1f892aadf9066c882e2129ee93085868e8b9220360e106f742c6ed` |

El archivo de 2026 se actualiza periódicamente. Si se descarga después del 8/12/2026, puede
no coincidir con la huella registrada y dar resultados algo distintos. El análisis usa los
registros hasta el 30/11/2026.

Licencia del código: MIT (ver `LICENSE`). Licencia de los datos: Licencia de Datos Abiertos de Uruguay. Fuente: Intendencia de Montevideo.
Los resultados derivados son responsabilidad del autor y no representan una posición de la Intendencia.

## Orden de ejecución

Los cuadernos deben ejecutarse **en orden**, porque cada uno usa lo que guardaron los anteriores.

```bash
uv sync                      # crea el entorno con las versiones exactas
cd notebooks
uv run jupyter nbconvert --to notebook --execute --inplace 0*.ipynb 10_*.ipynb 11_*.ipynb
```

También pueden abrirse uno a uno con `uv run jupyter lab`.

| # | Cuaderno | Objetivo | Contenido | Resultados |
|---|---|---|---|---|
| 01 | `01_carga_depuracion` | Obj. 2 | Huellas SHA-256, unificación, registro de exclusiones, continuidad de circuitos | `resultados/01_depuracion/` |
| 02 | `02_descriptivo` | Obj. 1 | Volumen, estacionalidad, tipos de incidente, territorio, sobredispersión | `resultados/02_descriptivo/` |
| 03 | `03_dataset_circuito_dia` | Obj. 2 | Panel circuito-día, predictores, feriados, pruebas contra la fuga de información, división cronológica | `resultados/03_dataset/` |
| 04 | `04_baseline_estacional` | Obj. 3 | Modelo 1 | `resultados/04_baseline_estacional/` |
| 05 | `05_regresion_conteo` | Obj. 3 | Modelo 2: prueba de sobredispersión, Poisson frente a binomial negativa | `resultados/05_regresion_conteo/` |
| 06 | `06_random_forest` | Obj. 3 | Modelo 3: búsqueda en grilla (18 combinaciones) | `resultados/06_random_forest/` |
| 07 | `07_gradient_boosting` | Obj. 3 | Modelo 4: grilla (12 combinaciones) y detención temprana | `resultados/07_gradient_boosting/` |
| 08 | `08_comparacion_estadistica` | Obj. 3 / hipótesis | MAE, RMSE, Wilcoxon con ajuste de Holm, robustez por circuito, Diebold-Mariano | `resultados/08_comparacion/` |
| 09 | `09_interpretabilidad` | Obj. 4 | Importancia por permutación y SHAP | `resultados/09_interpretabilidad/` |
| 10 | `10_utilidad_operativa` | Obj. 5 | Cobertura de los circuitos priorizados frente al criterio histórico | `resultados/10_utilidad_operativa/` |
| 11 | `11_circuitos_discontinuos` | Apartado 3.5 | Circuitos con meses sin solicitudes en 2026 | `resultados/11_circuitos_discontinuos/` |

Cada cuaderno empieza con una celda que indica a qué objetivo específico responde, qué
archivos lee y cuáles produce. El resto está organizado en secciones, con celdas de texto
que explican cada paso. Al final guarda sus tablas (CSV), figuras (PNG) y un archivo
`conclusiones.md` con los hallazgos parciales. `resultados/00_CONCLUSIONES_FINALES.md`
reúne la síntesis de todo el trabajo empírico.

## Estructura

```
datos/raw/            archivos originales (no incluidos; ver «Datos») y metadatos.txt
datos/procesados/     se genera al ejecutar los cuadernos (solicitudes depuradas, panel, predicciones)
src/tesis_utils.py    rutas, fechas de corte, predictores, métricas y pruebas estadísticas comunes
notebooks/            cuadernos 01 a 11, ya ejecutados y con sus salidas
resultados/           una carpeta por cuaderno con tablas, figuras y conclusiones
pyproject.toml        dependencias
uv.lock               versiones exactas del entorno
```

## Reproducibilidad

- Semilla aleatoria fija (`SEMILLA = 2026` en `src/tesis_utils.py`) para el random forest,
  la importancia por permutación y la muestra de valores SHAP.
- División cronológica fija: entrenamiento de 2023 a 2024, validación en 2025 y prueba de
  enero a noviembre de 2026. El período de prueba se usa una sola vez.
- Los predictores solo usan información disponible al cierre del día anterior. Las dos pruebas
  automáticas del cuaderno 03 detienen la ejecución si detectan fuga de información.

## Cómo citar

De León Scarone, M. (2026). *Evaluación comparativa de modelos para predecir reclamos de
limpieza en Montevideo: código fuente y cuadernos de análisis* (Versión 1.0.0) [Software].
GitHub. https://github.com/matiasdeleon89/tesis-cesuma

