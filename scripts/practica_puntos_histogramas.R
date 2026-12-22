%%R
library(ggplot2)
library(dplyr)

guardar <- function(p, nombre, width = 7, height = 4) {
  ggsave(file.path("figuras", paste0(nombre, ".png")),
         p, width = width, height = height, dpi = 150, bg = "white")
}

dir.create("figuras", showWarnings = FALSE)

# 1. Carga y verificación
ventas <- read.csv("data/ventas_express.csv")
str(ventas)
print(head(ventas))
print(colSums(is.na(ventas)))

# 2. Tablas resumen
resumen_tienda <- ventas |>
  group_by(tienda) |>
  summarise(
    n = n(),
    media = mean(ventas),
    mediana = median(ventas),
    desv = sd(ventas),
    minimo = min(ventas),
    maximo = max(ventas),
    .groups = "drop"
  ) |>
  arrange(desc(mediana))

resumen_tipo <- ventas |>
  group_by(tipo_dia) |>
  summarise(
    n = n(),
    media = mean(ventas),
    mediana = median(ventas),
    desv = sd(ventas),
    minimo = min(ventas),
    maximo = max(ventas),
    .groups = "drop"
  ) |>
  arrange(desc(mediana))

print(resumen_tienda)
print(resumen_tipo)

orden_tienda <- resumen_tienda |> pull(tienda)
ventas <- ventas |>
  mutate(
    tienda = factor(tienda, levels = orden_tienda),
    tipo_dia = factor(tipo_dia, levels = c("Laborable", "Fin de semana"))
  )

limites <- range(ventas$ventas, na.rm = TRUE)
media <- mean(ventas$ventas, na.rm = TRUE)
mediana <- median(ventas$ventas, na.rm = TRUE)

# 3. Gráfico de puntos por tienda
set.seed(7)
p1 <- ggplot(ventas, aes(x = tienda, y = ventas)) +
  geom_jitter(width = 0.16, height = 0, alpha = 0.65, size = 2, color = "#4582D9") +
  stat_summary(fun = median, fun.min = median, fun.max = median,
               geom = "errorbar", width = 0.5, color = "#8a6d1f", linewidth = 1.1) +
  labs(title = "Ventas diarias por tienda - piloto express (30 dias)",
       x = "Tienda", y = "Ventas diarias (USD)") +
  coord_cartesian(ylim = c(0, 4000)) +
  theme_minimal()
guardar(p1, "puntos_ventas_tienda_R")

# 4. Puntos por tienda y tipo de día
set.seed(7)
p2 <- ggplot(ventas, aes(x = tienda, y = ventas, color = tipo_dia)) +
  geom_jitter(width = 0.16, height = 0, alpha = 0.65, size = 2) +
  scale_color_manual(values = c("Laborable" = "#6771C7", "Fin de semana" = "#3FDE2F")) +
  labs(title = "Ventas diarias por tienda y tipo de dia",
       x = "Tienda", y = "Ventas diarias (USD)", color = "Tipo de dia") +
  coord_cartesian(ylim = c(0, 4000)) +
  theme_minimal()
guardar(p2, "puntos_ventas_tipo_dia_R")

# 5. Histogramas (10, 20 y 40 intervalos)
for (b in c(10, 20, 40)) {
  p <- ggplot(ventas, aes(x = ventas)) +
    geom_histogram(bins = b, boundary = limites[1],
                   fill = "#6771C7", color = "white") +
    labs(title = paste("Distribucion de ventas diarias (", b, "intervalos)"),
         x = "Ventas diarias (USD)", y = "Dias") +
    coord_cartesian(xlim = c(0, 4000)) +
    theme_minimal()

  if (b == 20) {
    p <- p +
      geom_vline(xintercept = media, color = "#872116", linewidth = 1.1) +
      geom_vline(xintercept = mediana, color = "#C4DE5B", linetype = "dashed", linewidth = 1.1) +
      labs(subtitle = sprintf("Media: %.0f USD (solida) | Mediana: %.0f USD (discontinua)", media, mediana))
  }
  guardar(p, paste0("hist_bins", b, "_R"))
}

# 6. Histograma separado por tipo de día
mediana_tipo <- ventas |>
  group_by(tipo_dia) |>
  summarise(mediana = median(ventas), .groups = "drop")

p_facet <- ggplot(ventas, aes(x = ventas, fill = tipo_dia)) +
  geom_histogram(bins = 20, boundary = limites[1],
                 color = "white", show.legend = FALSE) +
  geom_vline(data = mediana_tipo, aes(xintercept = mediana),
             inherit.aes = FALSE, linetype = "dashed", linewidth = 0.8) +
  scale_fill_manual(values = c("Laborable" = "#6771C7", "Fin de semana" = "#3FDE2F")) +
  facet_wrap(~ tipo_dia, ncol = 2) +
  labs(title = "Ventas diarias por tipo de dia (20 intervalos)",
       x = "Ventas diarias (USD)", y = "Dias") +
  coord_cartesian(xlim = c(0, 4000), ylim = c(0, 30)) +
  theme_minimal()
guardar(p_facet, "hist_por_tipo_dia_R", width = 9, height = 4)

# 7. Verificación de conteos y extremos
for (b in c(10, 20, 40)) {
  h <- hist(ventas$ventas,
            breaks = seq(limites[1], limites[2], length.out = b + 1),
            plot = FALSE)
  cat("Bins", b, "-> ceros:", sum(h$counts == 0), "max:", max(h$counts), "\n")
}

cat("\n=== 3 menores ===\n")
print(head(ventas[order(ventas$ventas), c("fecha", "tienda", "tipo_dia", "ventas")], 3))
cat("\n=== 3 mayores ===\n")
print(head(ventas[order(-ventas$ventas), c("fecha", "tienda", "tipo_dia", "ventas")], 3))
cat("\nFiguras en figuras/:\n")
print(list.files("figuras", pattern = "\\.png$"))
