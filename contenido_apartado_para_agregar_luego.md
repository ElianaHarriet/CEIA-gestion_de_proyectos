# Contenido apartado para agregar luego

## Resultados esperados y métricas de éxito

Se espera que al finalizar el proyecto se disponga de:

- Un pipeline automatizado y documentado para la segmentación y clasificación de árboles individuales a partir de nubes de puntos LiDAR.
- Nubes de puntos clasificadas por árbol individual con alta precisión de segmentación (IoU ≥ 0.7, F1 de instancias ≥ 0.75).
- Clasificación de árboles por familia con macro-F1 ≥ 0.70, y si es posible, clasificación a nivel de especie.
- Base de datos estructurada de árboles individuales con variables estructurales (altura, volumen, copa) y categoría taxonómica.
- Análisis de generalización del modelo entre sitios (cross-site validation) y reporte de limitaciones.
- Documentación técnica completa del pipeline, incluyendo código, notebooks, y guías de uso.

Las métricas de evaluación incluirán: para segmentación, Intersection over Union (IoU) a nivel de árbol, F1-score de instancias y tasa de detección; para clasificación, macro-F1, accuracy global, F1 por clase y matriz de confusión; y para rendimiento operativo, tiempo de procesamiento por hectárea o por millón de puntos.

**Nota:** Este contenido probablemente irá en la sección de alcance o en criterios de aceptación de historias de usuario.

---

## Riesgos principales y mitigaciones

Los riesgos identificados incluyen:

- **Acceso limitado a recursos de cómputo (GPU):** Se gestionará tempranamente el acceso a recursos facilitados por LSE mediante interacción con otros organismos, o plataformas cloud disponibles para estudiantes (Google Colab, Kaggle, Azure for Students).
- **Desconocimiento de la estructura y calidad de los datos:** Se dedicará una fase inicial del proyecto a la exploración y documentación de los datos, en coordinación directa con INTA (ver documento de preguntas pendientes).
- **Desbalance de clases (especies dominantes vs. raras):** Se aplicarán técnicas de ponderación, data augmentation, oversampling y, si es necesario, aprendizaje semi-supervisado.
- **Variabilidad intersitio (diferencias en composición, densidad, topografía):** Se implementará validación cruzada entre sitios para medir generalización y se documentarán limitaciones específicas.

**Nota:** Este contenido debe ir en la sección 13 "Gestión de riesgos" del charter.
