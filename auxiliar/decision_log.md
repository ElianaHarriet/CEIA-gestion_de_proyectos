# Decision & Pending Data Log

Fecha: 2025-11-09

## Resumen de respuestas recientes
- Categorías finales (≤6): Aún no definidas; se determinarán tras exploración de datos.
- Etiquetas (120 árboles georreferenciados): Cronograma desconocido; se trabajará durante la semana para confirmar disponibilidad y modalidad (batch vs incremental).
- RGB (resolución, cobertura, formato): Sin datos concretos todavía; dependerá de confirmación simultánea con etiquetas.
- Split espacial preferido inicial: Hold-out por cuadrantes (≈70/30) para prototipo; posibilidad de reconsiderar k-fold espacial tras beta.
- Capacidad / horas: Proyecto total estimado en 600 h distribuidas en 12 meses (≈50 h/mes, ≈12.5 h/semana). Nota interna: disponibilidad real semanal esperada menor (5–7 h) pero no documentar en plan formal.
- Herramientas: Stack base (R + lidR / PDAL, Python + scikit-learn + XGBoost / LightGBM). Ajustes y ampliaciones se definirán conforme avance.

## Implicancias para planificación
1. Riesgo de retraso en HU3–HU5 si etiquetas no llegan completas temprano.
2. HU6 (RGB) permanece condicional; no comprometer cronograma crítico.
3. Validación intra-sitio inicial usará cuadrantes; preparar script parametrizable para alternar a k-fold espacial si se decide.
4. Estimaciones WBS se mantienen pero revisar burndown real vs plan de 600 h.

## Próximas verificaciones
- Confirmar listado preliminar de especies/familias (target ≤6) tras primera exploración.
- Confirmar fecha de entrega de shapefile/CSV de etiquetas.
- Verificar disponibilidad de ortomosaico RGB y metadatos (GSD, fecha de captura).

## Acciones sugeridas (pendientes)
- Preparar script de exploración para extracción de candidatos de especies (HU8 soporte).
- Escribir checklist de validación de etiquetas cuando se reciban.
- Definir convención de nombres de cuadrantes (Q1–Q4) para hold-out.

---
Este log se actualizará conforme se reciban definiciones y datos.