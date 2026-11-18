#!/usr/bin/env Rscript
# Plantilla M6 NOx: ejemplo EN 14211 y modelo NO2=(NOx-NO)/eta con covarianza.
# Solo presupuestos de analizadores: gas/patrón de calibración es entrada, no objeto propio.
# Los casos EN, diferencial y Tipo B son alternativas: no sumar sus efectos solapados.

anexo_f <- data.frame(
  componente = c("repetibilidad cero", "repetibilidad concentración (candidata)",
                 "falta de ajuste", "presión muestra", "temperatura muestra",
                 "temperatura entorno", "tensión", "H2O", "otros interferentes",
                 "promediación", "reproducibilidad campo", "deriva cero", "deriva span",
                 "diferencia muestra/calibración", "eficiencia convertidor",
                 "gas calibración", "gas cero"),
  u = c(0.09, 0.09, 0.90, 0.06, 0.26, 0.44, 0.02, 0.249, 0.35,
        2.70, 3.22, 0.58, 1.44, 1.04, 2.08, 2.08, 0.60),
  incluida = c(TRUE, FALSE, rep(TRUE, 15))
)
anexo_f$factor_varianza <- c(2, rep(1, 16))
anexo_f$varianza <- ifelse(anexo_f$incluida, anexo_f$factor_varianza * anexo_f$u^2, 0)
suma_filas_info <- sum(anexo_f$varianza)
suma_publicada <- 30.4
uc_publicado <- 5.5
k <- 2
U_publicado <- k * uc_publicado
W_publicado <- 100 * U_publicado / 104

cat("Ejemplo informativo EN 14211 Anexo F (BS EN 14211:2012, F.4, PDF p. física 90)\n")
cat(sprintf("F.4 publica suma=%.1f (nmol/mol)^2; uc=%.1f nmol/mol; incertidumbre expandida relativa=10.6 %%\n",
            suma_publicada, uc_publicado))
cat(sprintf("Con k=2: U=%.1f nmol/mol; W=%.1f %%\n", U_publicado, W_publicado))
cat(sprintf("Suma de varianzas calculadas desde las filas (solo informativa)=%.2f (nmol/mol)^2\n",
            suma_filas_info))
print(anexo_f, row.names = FALSE)

presupuesto_diferencial <- function(nox, no, eta, u_nox, u_no, u_eta, rho = 0) {
  cov_nox_no <- rho * u_nox * u_no
  diferencia <- nox - no
  y <- diferencia / eta
  c_nox <- 1 / eta
  c_no <- -1 / eta
  c_eta <- -diferencia / eta^2
  var_canales <- c_nox^2 * u_nox^2 + c_no^2 * u_no^2 +
    2 * c_nox * c_no * cov_nox_no
  var_eta <- c_eta^2 * u_eta^2
  data.frame(no2 = y, rho = rho, covarianza = cov_nox_no,
             var_canales = var_canales, var_eta = var_eta,
             u_c = sqrt(var_canales + var_eta), U_k2 = 2 * sqrt(var_canales + var_eta))
}

sin_cov <- presupuesto_diferencial(205, 200, 0.97, 1.2, 1.0, 0.01, rho = 0)
con_cov <- presupuesto_diferencial(205, 200, 0.97, 1.2, 1.0, 0.01, rho = 0.70)
cat("\nCaso diferencial a baja concentración\n")
print(rbind(sin_cov, con_cov), row.names = FALSE)
stopifnot(con_cov$u_c < sin_cov$u_c)
stopifnot(abs(sin_cov$u_c - 1.6112373) < 1e-6,
          abs(con_cov$u_c - 0.9003117) < 1e-6)
stopifnot(suma_publicada == 30.4, uc_publicado == 5.5,
          U_publicado == 11.0, abs(W_publicado - 10.576923) < 1e-6,
          nrow(anexo_f) == 17, sum(anexo_f$incluida) == 16)
u_r_C <- max(sqrt(2) * anexo_f$u[2], 3.22)
stopifnot(u_r_C == 3.22)
cat("[OK] F.4: suma publicada=30.4, uc=5.5; U=11.0 nmol/mol y W=10.6 %\n")
cat("[OK] covarianza aplicada con signos de sensibilidad; W redondea a 10.6 %\n")

# ---------------------------------------------------------------------------
# CASO Tipo B NOx @ 100 nmol/mol — espejo de M4 (SOL_M6_TipoB_NOx.md)
# 7 filas, ci=1, gl=Inf, independiente, FS=200 nmol/mol. Cuatro filas SUPUESTO para auditoría.
# ---------------------------------------------------------------------------
DIV_TB <- c(normal_u = 1, normal_U_k2 = 2, rectangular = sqrt(3))
caso_tipoB_nox <- data.frame(
  componente = c("ruido RMS", "deriva cero 24h", "deriva span 24h SUPUESTO",
                 "linealidad", "H2O SUPUESTO", "convertidor SUPUESTO",
                 "certificado gas SUPUESTO"),
  descripcion = c("0.30 nmol/mol RMS, normal",
                  "limite 1.0 nmol/mol, rectangular",
                  "SUPUESTO 1.5% lectura 24h (spec real por semana sobre FS)",
                  "1% FS=2.0 nmol/mol, rectangular",
                  "SUPUESTO 0.60 nmol/mol EN Anexo F sin validacion local",
                  "SUPUESTO 1.20 nmol/mol EN informativo, rectangular",
                  "U=1.8 nmol/mol k=2 SUPUESTO"),
  valor = c(0.30, 1.0, 1.5, 2.0, 0.60, 1.20, 1.8),
  pdf = c("normal_u", "rectangular", "rectangular", "rectangular",
          "rectangular", "rectangular", "normal_U_k2"),
  ci = 1, gl = Inf, stringsAsFactors = FALSE
)
caso_tipoB_nox$divisor <- DIV_TB[caso_tipoB_nox$pdf]
caso_tipoB_nox$u <- caso_tipoB_nox$valor / caso_tipoB_nox$divisor
caso_tipoB_nox$u_i <- abs(caso_tipoB_nox$ci) * caso_tipoB_nox$u
caso_tipoB_nox$u2 <- caso_tipoB_nox$u_i^2
uc_tb <- sqrt(sum(caso_tipoB_nox$u2))
caso_tipoB_nox$var_pct <- 100 * caso_tipoB_nox$u2 / uc_tb^2
caso_tipoB_nox$ranking <- rank(-caso_tipoB_nox$var_pct, ties.method = "min")
U_tb <- 2 * uc_tb
W_tb <- 100 * U_tb / 100
cat("\n== Caso Tipo B NOx @ 100 nmol/mol (espejo M4) ==\n")
print(caso_tipoB_nox[order(caso_tipoB_nox$ranking), c("componente","valor","pdf","divisor","u","u_i","var_pct","ranking")], row.names=FALSE)
cat(sprintf("u_c=%.4f nmol/mol | U(k=2)=%.4f nmol/mol | W=%.2f %% | sum u2=%.4f (nmol/mol)^2\n", uc_tb, U_tb, W_tb, sum(caso_tipoB_nox$u2)))
stopifnot(abs(uc_tb - 1.9791) < 0.005)
stopifnot(abs(sum(caso_tipoB_nox$u2) - 3.9167) < 0.005)
stopifnot(abs(W_tb - 3.96) < 0.05)
cat("[OK] Caso Tipo B NOx verifica u_c=1.98 nmol/mol, U=3.96 nmol/mol, W=3.96 %\n")

# ---------------------------------------------------------------------------
# COMPARATIVA 3 fichas reales FS 200 nmol/mol @100 nmol/mol — APNA-370 vs 42i vs T200
# Fuentes: APNA-370 manual (GZ9100497232L), p. física 104; Thermo 42i Table1-1; Teledyne T200 SAL000046J / manual Table2-1
# APNA no especifica ruido; se usa reproducibilidad ±1%FS. Certificado U=1.8 k=2 SUPUESTO comun.
# ---------------------------------------------------------------------------
DIV_C <- c(normal_u=1, normal_U_k2=2, rectangular=sqrt(3))
comparativa <- function(nombre, df) {
  df$divisor <- DIV_C[df$pdf]
  df$u <- df$valor / df$divisor
  df$u_i <- abs(df$ci)*df$u
  df$var <- df$u_i^2
  uc <- sqrt(sum(df$var))
  df$var_pct <- 100*df$var/uc^2
  U <- 2*uc; W <- 100*U/100
  cat(sprintf("\n== %s @100 nmol/mol FS200 == u_c=%.3f U=%.3f W=%.2f%% sum=%.3f\n", nombre, uc, U, W, sum(df$var)))
  print(df[order(-df$var_pct), c("componente","valor","pdf","u","var_pct")], row.names=FALSE)
  return(c(uc=uc, U=U, W=W, sum=sum(df$var)))
}
apna <- data.frame(componente=c("reproducibilidad 1%FS","deriva cero 1%FS/día","deriva span 1%FS/día","linealidad 1%FS","certificado SUPUESTO"),
  valor=c(2.0,2.0,2.0,2.0,1.8), pdf=c("rectangular","rectangular","rectangular","rectangular","normal_U_k2"), ci=1, stringsAsFactors=FALSE)
t42i <- data.frame(componente=c("ruido 0.20 nmol/mol","deriva cero 0.40 nmol/mol","deriva span 1%FS","linealidad 1%FS","certificado SUPUESTO"),
  valor=c(0.20,0.40,2.0,2.0,1.8), pdf=c("normal_u","rectangular","rectangular","rectangular","normal_U_k2"), ci=1, stringsAsFactors=FALSE)
t200 <- data.frame(componente=c("ruido <0.1 nmol/mol","deriva cero 0.5 nmol/mol","deriva span 0.5%FS","linealidad 1%FS","certificado SUPUESTO"),
  valor=c(0.10,0.5,1.0,2.0,1.8), pdf=c("normal_u","rectangular","rectangular","rectangular","normal_U_k2"), ci=1, stringsAsFactors=FALSE)
r_apna <- comparativa("APNA-370", apna)
r_42i  <- comparativa("Thermo 42i", t42i)
r_t200 <- comparativa("Teledyne T200", t200)
stopifnot(abs(r_apna["uc"] - sqrt(6.143333333333)) < 1e-8)
stopifnot(abs(r_42i["uc"] - sqrt(3.57)) < 1e-8)
stopifnot(abs(r_t200["uc"] - sqrt(2.57)) < 1e-8)
cat("[OK] comparativa APNA/42i/T200 verifica uc 2.479 / 1.89 / 1.60 nmol/mol\n")
