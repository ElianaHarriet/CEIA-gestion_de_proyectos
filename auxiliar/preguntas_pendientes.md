# Preguntas pendientes a investigar con INTA

## Datos y etiquetas de campo

1. **Método de recolección**: ¿Cómo se tomaron las etiquetas de campo (parcelas, transectas, apps móviles, GPS)?
3. **Formato de los datos de campo**: ¿En qué formato están (CSV, shapefile, base de datos)? ¿Cómo se vinculan con las coordenadas de la nube de puntos?
5. **Calidad de matching**: ¿Calidad/consistencia de IDs campo ↔ árbol LiDAR? ¿Ambigüedades o ruido conocido?

## Adquisición y calidad LiDAR/RGB

7. **Modelo del sensor LiDAR**: ¿Qué equipo se usó (fabricante, modelo)? ¿Es LiDAR aerotransportado o terrestre?
8. **Parámetros de vuelo**: ¿Qué altura/velocidad de vuelo? ¿Cuál es el solape entre pasadas?
9. **Densidad de puntos**: ¿Cuál es la densidad promedio (puntos/m²)? ¿Varía entre sitios?
10. **Precisión y calibración**: ¿Qué precisión horizontal/vertical tiene el sensor? ¿Se hizo calibración específica?
11. **Condiciones de adquisición**: ¿En qué época del año se tomaron los datos? ¿Hay diferencias de iluminación, sombra, cobertura de nubes?
14. **Especificaciones técnicas**: Densidad promedio (pts/m²), precisión vertical esperada, CRS por defecto, tamaño de tiles estándar y solapes.

## Preprocesamiento y segmentación actual

15. **Pipeline actual**: ¿Qué pasos de preproceso se aplican hoy (filtrado, normalización, clasificación ground/vegetation)?
17. **Segmentación de árboles**: ¿El algoritmo actual de segmentación individual es suficientemente bueno? ¿Cuál es la tasa de error (falsos positivos/negativos)?
18. **Features extraídas**: ¿Qué variables se exportan actualmente por árbol (altura, volumen, copa, forma)? ¿En qué formato?
19. **Limitaciones conocidas**: ¿Qué problemas tienen identificados (árboles muy juntos, sotobosque denso, oclusión)?
20. **Reproducibilidad**: ¿El flujo actual está documentado/automatizado o es manual?
21. **Método preferido para DTM/DSM/ground**: ¿Parámetros base recomendados?
22. **Tolerancia T del offset**: ¿Valor inicial sugerido: ±0,10 m, ±0,20 m, otro?
23. **Variables estructurales prioritarias**: altura, área/volumen copa, densidad, forma, otros descriptores?
24. **Esquema de salida**: ¿Nombres, unidades, formato tabular preferido?

## Métricas y validación detalladas

25. **Métricas de segmentación**: ¿Cómo se evaluará la calidad de segmentación por árbol (IoU, matching por centroides, F1 de instancias)?
26. **Métricas de clasificación**: ¿Cuál será la métrica principal (macro-F1, accuracy, F1 por clase)? ¿Se reportará por familia y especie?
27. **Validación espacial**: ¿Se hará cross-site (entrenar en un bosque, testear en otro) para medir generalización?
28. **Baseline de performance**: ¿Hay un método actual con el que comparar? ¿Qué nivel de precisión se considera aceptable (ej. macro-F1 ≥ 0.70)?
29. **Evaluación de throughput**: ¿Se medirá tiempo de procesamiento por hectárea o por millón de puntos?
30. **Validación cross-site**: ¿Confirmado que existe al menos un par de sitios aptos para "entreno A → test B"?
31. **Umbrales de aceptación**: ¿Confirmar macro-F1 ≥ 0,70 familia, ≥ 0,60 especie? ¿Balanced accuracy requerido?
32. **Métricas adicionales**: ¿Precisión/recall por clase, curvas PR?
33. **Formato de reporte**: ¿PDF, HTML, notebook?

## Modelado y técnicas

34. **Preferencia de modelos**: ¿Baseline con modelos clásicos (GBM/RF) vs. deep learning (point-based)?
35. **Tratamiento de desbalance**: ¿Reweighting, focal loss, sampling esperado o preferido?
36. **Interpretabilidad**: ¿Nivel de explainability requerido (SHAP, feature importances)?
37. **Datos RGB**: ¿Disponibilidad de ortomosaicos RGB co-registrados para todos los sitios? ¿Resolución/GSD?
38. **Integración RGB**: ¿Preferencia por integrar solo si aporta ≥2–3 pp en macro-F1?

## Exportes y entregables

39. **Formatos de salida**: ¿Confirmados CSV/Parquet (tabular), GeoPackage/GeoJSON (geoespacial), LAS etiquetado?
40. **Estructura de carpetas**: ¿Acordada (data/raw, processed, models/, reports/, logs/, configs/)?
41. **Tutorial para INTA**: ¿README operativo + ejemplo mínimo reproducible?

## Infraestructura y recursos computacionales

42. **Entorno de desarrollo**: ¿Se prefiere trabajar con contenedores (Docker), notebooks (Jupyter), o scripts standalone?

## Riesgos y desconocidos sobre los datos

_(Las preguntas sobre variabilidad intersitio y temporalidad ya no aplican con el alcance ajustado de 1 solo sitio)_

## Estado del arte

46. **Métodos tradicionales ML**: ¿Qué papers/estudios aplican Random Forest o XGBoost a clasificación de especies con LiDAR? ¿En qué contextos (bosques templados, tropicales, etc.)?
47. **Deep learning para nubes de puntos 3D**: Buscar revisiones bibliográficas recientes sobre PointNet, PointCNN, DGCNN, etc. aplicados a forestería.
48. **Aplicaciones en bosques nativos argentinos**: ¿Hay antecedentes locales de clasificación de especies con LiDAR/IA en NOA o similar?
49. **Benchmarks y datasets públicos**: ¿Existen datasets públicos de nubes de puntos LiDAR forestales con etiquetas de especie? ¿Se pueden usar para preentrenamiento o comparación?
50. **Técnicas de semi-supervisado y contrastivo en forestería**: ¿Qué trabajos recientes combinan estas técnicas con datos LiDAR?

---

**Notas adicionales**:
- Confirmar acceso a los datos y permisos de escritura/lectura antes de comenzar la exploración técnica.
