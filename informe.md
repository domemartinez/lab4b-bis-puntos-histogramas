# Informe — Puntos e histogramas: el piloto Express (Práctica 4b-bis)

**Para:** Gerencia de RetailAndina S.A. 

**De:** Equipo de Business Intelligence - Bryan Magrisca y Doménica Martínez

**Fecha:** 21/12/2026

## Resumen ejecutivo

Las ventas diarias del piloto Express muestran dos comportamientos claros en lugar de una sola campana. Los días laborables se ubican alrededor de 1,573.50 USD de mediana, mientras que los fines de semana suben a 2,470.50 USD, una diferencia de 897.00 USD. Antes de escalar el formato conviene revisar el cierre bajo de El Batán el 2026-11-15 y confirmar si el pico de Samborondón el 2026-11-21 responde a una acción puntual o a demanda sostenida.

## 1. Datos y verificación

| Verificación | Resultado |
|---|---|
| Registros totales | 120 |
| Tiendas | 4: Samborondón, Cumbayá, El Inca y El Batán |
| Días por tienda | 30 |
| Días laborables | 80 |
| Días de fin de semana | 40 |
| Valores faltantes | 0 |

El cierre cuadra en 4 por 30 igual a 120 registros y 80 más 40 igual a 120 días, entre el 24/10/2026 y el 22/11/2026. Mantener la misma cobertura por tienda evita que un local con más fines de semana parezca más fuerte por calendario.

## 2. Tabla resumen

### Por tienda

| Tienda | n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
|---|---:|---:|---:|---:|---:|---:|
| Samborondón | 30 | 2,115.33 | 1,858.00 | 547.47 | 1,566 | 3,781 |
| Cumbayá | 30 | 1,999.33 | 1,780.00 | 456.50 | 1,445 | 2,738 |
| El Inca | 30 | 1,788.97 | 1,589.50 | 440.37 | 1,274 | 2,558 |
| El Batán | 30 | 1,569.70 | 1,482.00 | 503.36 | 320 | 2,472 |

### Por tipo de día

| Tipo de día | n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
|---|---:|---:|---:|---:|---:|---:|
| Laborable | 80 | 1,583.09 | 1,573.50 | 242.69 | 1,025 | 2,534 |
| Fin de semana | 40 | 2,438.82 | 2,470.50 | 473.28 | 320 | 3,781 |
| **Todos** | 120 | 1,868.33 | 1,731.50 | 525.93 | 320 | 3,781 |

Samborondón registra la mediana más alta con 1,858.00 USD, por encima de los 1,482.00 USD de El Batán. La brecha entre fines de semana y laborables llega a 897.00 USD. Frente a los extremos de 320 y 3,781 USD, la mediana resume mejor el día típico que la media.

## 3. Gráfico de puntos

<img src="figuras/puntos_ventas_tienda.png" alt="Puntos por tienda" width="520">

Grafica cada observación diaria con jitter leve y transparencia, ordenando las tiendas por su mediana marcada en horizontal. El grueso cae entre 1,200 y 2,700 USD, y un promedio escondería tanto los 3,781 USD de Samborondón como los 320 USD de El Batán.

<img src="figuras/puntos_ventas_tipo_dia.png" alt="Puntos por tipo de día" width="520">

Mantiene la misma dispersión por tienda pero colorea cada día según su tipo para separar franjas. Los laborables se ubican entre 1,025 y 2,534 USD y los fines de semana entre 1,906 y 3,781 USD; fuera de su grupo quedan el domingo de 320 USD en El Batán y el pico de 3,781 USD en Samborondón.

## 4. Histogramas y elección de intervalos

| Bins | Lectura | Problema |
|---:|---|---|
| 10 | Contorno general, con máximo de 42 y 2 vacíos. | Junta demasiado y borra el valle entre grupos. |
| 20 | Forma clara, con máximo de 26 y 7 vacíos. | Deja huecos en las colas por los días extremos. |
| 40 | Detalle fino, con máximo de 15 y 17 vacíos. | Introduce ruido y parte la lectura en barras cortas. |

<img src="figuras/hist_bins10.png" alt="Histograma 10 bins" width="460">
<img src="figuras/hist_bins20.png" alt="Histograma 20 bins" width="460">
<img src="figuras/hist_bins40.png" alt="Histograma 40 bins" width="460">

**Bins elegidos:** 20. **Justificación con conteos:** sobre el rango de 320 a 3,781 USD, 10 intervalos dejan 2 vacíos y aplastan la separación; 40 dejan 17 vacíos y dispersan el conteo; 20 mantienen 7 vacíos y un máximo de 26 sin perder el perfil.

En el histograma de 20 intervalos con líneas de referencia, la media de 1,868.33 USD queda 136.83 USD arriba de la mediana de 1,731.50 USD. Esa separación ocurre porque los fines de semana tiran del promedio hacia arriba y dejan una referencia que no representa bien a ninguno de los dos grupos.

## 5. Histograma por tipo de día

<img src="figuras/hist_por_tipo_dia.png" alt="Histograma por tipo de día" width="640">

Compara ambos grupos en paneles con los mismos límites y escala, marcando la mediana de cada uno. Los laborables forman una curva estrecha alrededor de 1,573.50 USD con desviación de 242.69 USD, y los fines de semana suben a 2,470.50 USD con desviación de 473.28 USD. La forma bimodal del total nace de mezclar ambos grupos, no de una conducta propia de un día aislado.

## 6. Días atípicos

| Fecha | Día | Tienda | Tipo de día | Ventas (USD) | Explicación plausible |
|---|---|---|---|---:|---|
| 2026-11-15 | Dom | El Batán | Fin de semana | 320 | Posible cierre parcial, falla en caja o corte de servicio con solo 8 clientes. |
| 2026-11-21 | Sáb | Samborondón | Fin de semana | 3,781 | Promoción especial, actividad en la zona o pico de afluencia con 103 clientes. |
| 2026-11-06 | Vie | Cumbayá | Laborable | 2,534 | Arrastre de fin de semana largo o compras previas a descanso. |

Un registro de 3,377 USD en Samborondón el 2026-11-01 con 94 clientes luce alto frente al total, pero encaja en el tramo alto de los fines de semana. En cambio, 320 USD resulta anómalo incluso dentro de su propio grupo.

## 7. Interpretación para gerencia

El piloto funciona bajo dos ritmos operativos distintos, con caídas y picos puntuales que conviene separar del promedio general. Antes de escalar, gerencia debería auditar el domingo de El Batán, contrastar el sábado de Samborondón con campañas registradas y ajustar turnos e inventario según el tipo de día.

## Checklist antes de entregar

- [x] Las verificaciones cierran en 120, 30 por tienda y 80/40 por tipo.
- [x] La tabla resumen tiene n, media, mediana, desviación, mínimo y máximo.
- [x] Los puntos muestran una observación por día, no promedios.
- [x] El jitter es pequeño y no inventa categorías.
- [x] Los tres histogramas usan los mismos límites.
- [x] Los bins elegidos están justificados con los conteos.
- [x] El histograma por tipo de día usa los mismos bins y escala en ambos paneles.
- [x] Hay tres días atípicos con fecha y explicación plausible.
- [x] Cada gráfico tiene 2–3 líneas de interpretación con cifras.
- [x] El código corre desde la raíz del repositorio y guarda los gráficos en figuras/.
