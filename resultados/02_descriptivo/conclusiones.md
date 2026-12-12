# Conclusiones · 02 Análisis descriptivo (Objetivo 1)

Notebook: `notebooks/02_descriptivo.ipynb`

## Resultados

- **Volumen:** 2.769.635 solicitudes válidas ciudadanas en 175 circuitos (enero de 2023 a noviembre de 2026). La media diaria pasó de 1.566 en 2023 a 2.133 en 2024, 1.979 en 2025 y 2.081 en 2026. La variabilidad diaria es alta (desvío de 790 a 1.070).
- **Estacionalidad semanal marcada:** el lunes está 30 % por encima de la media y el sábado 29 % por debajo, con descenso progresivo de lunes a sábado. Es coherente con la acumulación del fin de semana que se reporta al inicio de la semana.
- **Estacionalidad anual:** los picos están en noviembre (índice 1,38), marzo (1,29) y diciembre (1,31); los valles en enero y agosto (0,75). Noviembre de 2026 fue el mes con más solicitudes en los circuitos incluidos.
- **Tipo de incidente:** «Residuos esparcidos» (48,4 %) y «Basura fuera del contenedor» (29,3 %) suman el 77,7 %. Siguen voluminosos (7,6 %) y contenedor desbordado (6,0 %). En 2026 aparece una categoría nueva, «Contenedor – Basural», y desde 2025 hay unos 24.000 válidos sin tipo.
- **Concentración territorial:** el 10 % de los circuitos concentra el 26 % de las solicitudes, el 20 % concentra el 42 % y la mitad concentra el 76 %.
- **Panel de los 95 circuitos:** 135.850 pares circuito-día, con media de 13,6, mediana de 9 y solo 4,6 % de ceros.
- **Sobredispersión generalizada:** los 95 circuitos tienen varianza mayor que la media (la mediana de la razón varianza/media es 9,9, con un rango de 3,3 a 28,3). Esto anticipa que la regresión de Poisson no es adecuada y orienta hacia la binomial negativa.
- **Circuitos discontinuos:** los 7 circuitos separados redujeron su demanda media mensual entre 53 % y 86 % de 2025 a 2026, y cinco de los siete no registraron solicitudes después de abril de 2026. El patrón es consistente con el retiro de contenedores del programa «hogares sustentables», aunque eso no se verificó con datos operativos.

## Implicancias para los modelos

1. El día de la semana es un predictor obvio, y el baseline estacional lo captura bien.
2. El cambio de nivel entre años y los picos de noviembre y marzo no los capta un promedio fijo. Ahí deberían ganar los modelos con rezagos y medias móviles.
3. La sobredispersión justifica la binomial negativa como regresión de conteo.
