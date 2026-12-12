# Conclusiones · 01 Carga y depuración

Notebook: `notebooks/01_carga_depuracion.ipynb` · Datos descargados el 8/12/2026 · Corte: 30/11/2026.

## Resultados

| Paso | Excluidos | Restantes |
|---|---:|---:|
| Registros publicados (2023-01-01 a 2026-12-07) | — | 4.172.663 |
| Fecha posterior al corte | 63.178 | 4.109.485 |
| Identificador duplicado en el mismo archivo | 0 | 4.109.485 |
| Inspección operativa (prefijo «Zona limpia») | 1.255.865 | 2.853.620 |
| No clasificado como válido | 55.515 | 2.798.105 |
| Sin circuito, código no válido o registro de prueba | 28.470 | 2.769.635 |
| Circuito intermitente o recodificado | 869.333 | 1.900.302 |
| Circuito discontinuo en 2026 (análisis aparte) | 49.921 | 1.850.381 |

- Quedan **95 circuitos** en la comparación principal, con el **66,8 %** de las solicitudes válidas ciudadanas. Otros 7 circuitos (A103, A104, A118, A119, D121, E116, G102) se analizan aparte.
- Los **registros de inspección** («Zona limpia…») aparecen en 2025 y entre enero y noviembre de 2026 representan cerca del 60 % de lo publicado (1.075.660 de 1.801.238 registros). En 2025 hay 125.978 marcados como «VALIDO». Sin el filtro por prefijo, el modelo habría confundido la actividad del servicio con demanda ciudadana.
- Los 15 identificadores repetidos entre archivos no son duplicados: la numeración se reinicia en 2025.

## Hallazgo clave: recodificación de circuitos

El criterio de continuidad excluye a los municipios CH y casi todo B, porque sus circuitos cambiaron de código durante el período:

- **CH:** CH1–CH9 (hasta 2023-06), luego CH01–CH13 (2023 a 2024-04), luego CH101–CH121 (desde 2023-11 o 2024-04).
- **B:** CAP1–CAP12 (hasta 2024-09), luego B01–B07 (desde 2024-09). Solo B101 y B102 quedan incluidos.

No hay una tabla oficial de equivalencias, así que no se pudieron empalmar las series. **Implicancia para la tesis:** los resultados describen a los municipios A, C, D, E, F y G (y dos circuitos de B), no a todo el departamento. Es la limitación que el tutor anticipó sobre «cambios en los circuitos durante el período».
