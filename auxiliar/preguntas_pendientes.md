# Preguntas pendientes a investigar con INTA

## Datos y etiquetas de campo

1. **Estado actual de las etiquetas**: ¿Las etiquetas de especies a nivel de árbol individual ya están disponibles o están en proceso de validación? ¿Cuál es el cronograma estimado de disponibilidad?
2. **Superficie etiquetada**: ¿Cuántas hectáreas tienen etiquetas de especie/familia a nivel árbol individual? ¿En qué proporción respecto al total de datos LiDAR adquiridos?
3. **Método de recolección**: ¿Cómo se tomaron las etiquetas de campo (parcelas, transectas, apps móviles, GPS)?
4. **Variables de campo disponibles**: ¿Qué información se registró por árbol (altura, DAP, especie/familia, coordenadas, fotos, estado sanitario)?
5. **Cantidad de especies/familias**: ¿Cuántas categorías hay? ¿Existe un desbalance marcado (especies dominantes vs. raras)?
6. **Calidad de las etiquetas**: ¿Hay inconsistencias o dudas en la identificación botánica? ¿Quién hizo la clasificación (botánico, técnico)?
7. **Formato de los datos de campo**: ¿En qué formato están (CSV, shapefile, base de datos)? ¿Cómo se vinculan con las coordenadas de la nube de puntos?

## Adquisición y calidad LiDAR/RGB

7. **Modelo del sensor LiDAR**: ¿Qué equipo se usó (fabricante, modelo)? ¿Es LiDAR aerotransportado o terrestre?
8. **Parámetros de vuelo**: ¿Qué altura/velocidad de vuelo? ¿Cuál es el solape entre pasadas?
9. **Densidad de puntos**: ¿Cuál es la densidad promedio (puntos/m²)? ¿Varía entre sitios?
10. **Precisión y calibración**: ¿Qué precisión horizontal/vertical tiene el sensor? ¿Se hizo calibración específica?
11. **Condiciones de adquisición**: ¿En qué época del año se tomaron los datos? ¿Hay diferencias de iluminación, sombra, cobertura de nubes entre sitios?
12. **Calidad de datos RGB**: ¿Qué resolución tienen las imágenes RGB? ¿Se usan para fotogrametría o solo apoyo visual?
13. **Cantidad de sitios/bosques**: ¿Cuántos bosques diferentes hay en el dataset? ¿Cuántas hectáreas por bosque?
14. **Formato de archivos LAS**: ¿Qué versión de LAS? ¿Están clasificados (ground/vegetation) o son nubes crudas?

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

26. **Acceso a GPU**: ¿Qué opciones de cómputo existen para alumnos (LSE, Google Colab, cluster universitario)?
27. **Restricciones de tiempo/costo**: ¿Hay límites en horas de GPU o cuota de almacenamiento?
28. **Almacenamiento de datos**: ¿Dónde están alojados los datos (servidor INTA, nube, disco local)? ¿Cuál es el tamaño total?
29. **Entorno de desarrollo**: ¿Se prefiere trabajar con contenedores (Docker), notebooks (Jupyter), o scripts standalone?

## Riesgos y desconocidos sobre los datos

30. **Conocimiento de la estructura de datos**: No conozco la estructura interna de los archivos LAS (campos, atributos, metadatos). ¿Hay documentación disponible?
31. **Completitud de los datos**: ¿Todos los sitios tienen la misma calidad/completitud de información? ¿Hay datos faltantes?
32. **Variabilidad intersitio**: ¿Hay diferencias marcadas en composición de especies, densidad de bosque, topografía entre sitios?
33. **Temporalidad**: ¿Los datos fueron tomados en diferentes años/estaciones? ¿Puede haber cambios en la estructura del bosque?

## Coordinación y entregables

34. **Frecuencia de reuniones**: ¿Con qué periodicidad se espera reportar avances a INTA?
35. **Formato de entregables intermedios**: ¿Qué tipo de informes/demos se esperan durante el desarrollo?
36. **Colaboración con UNJu**: ¿Hay alumnos o colaboradores de UNJu con quienes coordinar o compartir código/datos?
37. **Expectativas de documentación**: ¿INTA espera documentación técnica detallada del pipeline/modelos al finalizar?

## Conceptos técnicos a investigar

38. **PointNet++, RandLA-Net, KPConv**: ¿Qué son estas arquitecturas de deep learning para nubes de puntos? ¿Cuáles son sus ventajas/desventajas? ¿Son aplicables a mi caso de uso?
39. **Aprendizaje contrastivo**: ¿En qué consiste esta técnica? ¿Cómo se aplica a clasificación de especies en nubes de puntos?
40. **DTM/DSM**: ¿Qué son los modelos digitales de terreno (DTM) y de superficie (DSM)? ¿Cómo se generan a partir de LiDAR?
41. **CHM (Canopy Height Model)**: ¿Qué es el modelo de altura de copas? ¿Cómo se calcula y para qué se usa?
42. **Watershed**: ¿Qué es el algoritmo de watershed para segmentación? ¿Se aplica a nubes de puntos o a rasters derivados?
43. **Descriptores espectrales**: ¿Qué rol juega la información RGB en la extracción de features? ¿Se fusiona con datos LiDAR?
44. **IoU (Intersection over Union)**: ¿Cómo se calcula esta métrica para segmentación de árboles individuales? ¿Qué valor se considera bueno?
45. **Wang y colaboradores (2024)**: Buscar referencia bibliográfica completa. ¿Qué técnicas proponen para segmentación/clasificación de árboles con LiDAR?

## Estado del arte

46. **Métodos tradicionales ML**: ¿Qué papers/estudios aplican Random Forest o XGBoost a clasificación de especies con LiDAR? ¿En qué contextos (bosques templados, tropicales, etc.)?
47. **Deep learning para nubes de puntos 3D**: Buscar revisiones bibliográficas recientes sobre PointNet, PointCNN, DGCNN, etc. aplicados a forestería.
48. **Aplicaciones en bosques nativos argentinos**: ¿Hay antecedentes locales de clasificación de especies con LiDAR/IA en NOA o similar?
49. **Benchmarks y datasets públicos**: ¿Existen datasets públicos de nubes de puntos LiDAR forestales con etiquetas de especie? ¿Se pueden usar para preentrenamiento o comparación?
50. **Técnicas de semi-supervisado y contrastivo en forestería**: ¿Qué trabajos recientes combinan estas técnicas con datos LiDAR?

---

**Notas adicionales**:
- Priorizar preguntas 1-9, 15-17, 21-24, 26-28, 30-32 para poder avanzar con el diseño del pipeline y la planificación.
- Confirmar acceso a los datos y permisos de escritura/lectura antes de comenzar la exploración técnica.
- Investigar conceptos técnicos (38-45) para poder comprender y evaluar alternativas metodológicas.
- Realizar búsqueda bibliográfica (46-50) para fundamentar el estado del arte y posicionamiento del proyecto.
