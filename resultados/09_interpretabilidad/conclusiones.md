# Conclusiones · 09 Importancia de variables (Objetivo 4)

Notebook: `notebooks/09_interpretabilidad.ipynb` · Modelo analizado: gradient boosting (mejor MAE en prueba).

## Resultados

| Variable | Permutación: aumento del MAE | % | SHAP: % de la media abs. |
|---|---:|---:|---:|
| Rezago 1 día | 1,202 | 17,1 % | 20,0 % |
| Media 7 días | 1,160 | 16,5 % | 28,9 % |
| Día de la semana | 0,548 | 7,8 % | 12,1 % |
| Media 14 días | 0,307 | 4,4 % | 14,5 % |
| Feriado | 0,101 | 1,4 % | 2,4 % |
| Rezago 28 días | 0,054 | 0,8 % | 4,8 % |
| Rezago 14 días | 0,041 | 0,6 % | 4,7 % |
| Rezago 7 días | 0,036 | 0,5 % | 4,2 % |
| Mes | 0,026 | 0,4 % | 2,5 % |
| Media 28 días | 0,003 | 0,0 % | 5,8 % |

- **Las cuatro variables principales coinciden en ambas técnicas:** rezago de 1 día, media de 7 días, día de la semana y media de 14 días. Juntas explican el 76 % de la media |SHAP|.
- La concordancia de rankings es moderada (Spearman ρ = 0,67), y las diferencias se explican:
  - **Feriado:** 5.º por permutación y 10.º por SHAP. Ocurre en solo el 5 % de los días, así que su contribución promedio es pequeña. Pero cuando se permuta se asignan efectos de feriado a días comunes, lo que encarece mucho el error.
  - **Media de 28 días:** 10.ª por permutación y 5.ª por SHAP. Es redundante con las medias de 7 y 14 días: al permutarla, las otras la sustituyen. Es el sesgo por predictores correlacionados que señalan Strobl et al. (2007).
- **Robustez entre modelos:** el random forest da casi el mismo ranking (Spearman ρ = 0,85 con el gradient boosting).
- Mes y rezagos semanales aportan poco una vez que están la media de 7 días y el día de la semana.
- **Dirección del efecto:** el valor SHAP del rezago de 1 día y de la media de 7 días crece de forma monótona y casi lineal con el **logaritmo** de la variable. Hay persistencia, sin umbrales ni efectos inversos.

## Conclusión

La demanda de mañana se anticipa sobre todo con **lo que pasó ayer y en la última semana en el mismo circuito**, ajustado por el día de la semana. Esto responde la pregunta complementaria 2: el historial reciente del propio circuito es el predictor dominante, y el calendario anual aporta poco a corto plazo. También explica por qué la regresión de conteo compite tan bien: la relación dominante es de persistencia, monótona y casi multiplicativa, que es exactamente lo que modela un GLM log-lineal.
