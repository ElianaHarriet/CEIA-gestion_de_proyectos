# Preguntas pendientes a investigar con INTA

## Datos y etiquetas de campo

1. **Método de recolección**: ¿Cómo se tomaron las etiquetas de campo (parcelas, transectas, apps móviles, GPS)?
2. **Variables de campo disponibles**: ¿Qué información se registró por árbol (altura, DAP, especie/familia, coordenadas, fotos, estado sanitario)?
3. **Formato de los datos de campo**: ¿En qué formato están (CSV, shapefile, base de datos)? ¿Cómo se vinculan con las coordenadas de la nube de puntos?

## Adquisición y calidad LiDAR/RGB

7. **Modelo del sensor LiDAR**: ¿Qué equipo se usó (fabricante, modelo)? ¿Es LiDAR aerotransportado o terrestre?
8. **Parámetros de vuelo**: ¿Qué altura/velocidad de vuelo? ¿Cuál es el solape entre pasadas?
9. **Densidad de puntos**: ¿Cuál es la densidad promedio (puntos/m²)? ¿Varía entre sitios?
10. **Precisión y calibración**: ¿Qué precisión horizontal/vertical tiene el sensor? ¿Se hizo calibración específica?
11. **Condiciones de adquisición**: ¿En qué época del año se tomaron los datos? ¿Hay diferencias de iluminación, sombra, cobertura de nubes entre sitios?
12. **Calidad de datos RGB**: ¿Qué resolución tienen las imágenes RGB? ¿Se usan para fotogrametría o solo apoyo visual?

## Preprocesamiento y segmentación actual

15. **Pipeline actual**: ¿Qué pasos de preproceso se aplican hoy (filtrado, normalización, clasificación ground/vegetation)?
16. **Herramientas actuales**: ¿Qué software se usa (LiDR, CloudStation, PDAL, LAStools)? ¿Hay dependencias de licencias?
17. **Segmentación de árboles**: ¿El algoritmo actual de segmentación individual es suficientemente bueno? ¿Cuál es la tasa de error (falsos positivos/negativos)?
18. **Features extraídas**: ¿Qué variables se exportan actualmente por árbol (altura, volumen, copa, forma)? ¿En qué formato?
19. **Limitaciones conocidas**: ¿Qué problemas tienen identificados (árboles muy juntos, sotobosque denso, oclusión)?
20. **Reproducibilidad**: ¿El flujo actual está documentado/automatizado o es manual?

## Métricas y validación detalladas

21. **Métricas de segmentación**: ¿Cómo se evaluará la calidad de segmentación por árbol (IoU, matching por centroides, F1 de instancias)?
22. **Métricas de clasificación**: ¿Cuál será la métrica principal (macro-F1, accuracy, F1 por clase)? ¿Se reportará por familia y especie?
23. **Validación espacial**: ¿Se hará cross-site (entrenar en un bosque, testear en otro) para medir generalización?
24. **Baseline de performance**: ¿Hay un método actual con el que comparar? ¿Qué nivel de precisión se considera aceptable (ej. macro-F1 ≥ 0.70)?
25. **Evaluación de throughput**: ¿Se medirá tiempo de procesamiento por hectárea o por millón de puntos?

## Infraestructura y recursos computacionales

1.  **Entorno de desarrollo**: ¿Se prefiere trabajar con contenedores (Docker), notebooks (Jupyter), o scripts standalone?

## Riesgos y desconocidos sobre los datos

1.  **Completitud de los datos**: ¿Todos los sitios tienen la misma calidad/completitud de información? ¿Hay datos faltantes?
2.  **Variabilidad intersitio**: ¿Hay diferencias marcadas en composición de especies, densidad de bosque, topografía entre sitios?
3.  **Temporalidad**: ¿Los datos fueron tomados en diferentes años/estaciones? ¿Puede haber cambios en la estructura del bosque?

## Estado del arte

46. **Métodos tradicionales ML**: ¿Qué papers/estudios aplican Random Forest o XGBoost a clasificación de especies con LiDAR? ¿En qué contextos (bosques templados, tropicales, etc.)?
47. **Deep learning para nubes de puntos 3D**: Buscar revisiones bibliográficas recientes sobre PointNet, PointCNN, DGCNN, etc. aplicados a forestería.
48. **Aplicaciones en bosques nativos argentinos**: ¿Hay antecedentes locales de clasificación de especies con LiDAR/IA en NOA o similar?
49. **Benchmarks y datasets públicos**: ¿Existen datasets públicos de nubes de puntos LiDAR forestales con etiquetas de especie? ¿Se pueden usar para preentrenamiento o comparación?
50. **Técnicas de semi-supervisado y contrastivo en forestería**: ¿Qué trabajos recientes combinan estas técnicas con datos LiDAR?

---

**Notas adicionales**:
- Confirmar acceso a los datos y permisos de escritura/lectura antes de comenzar la exploración técnica.
