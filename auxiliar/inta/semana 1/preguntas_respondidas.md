# Preguntas respondidas - Semana 1 (Noviembre 2025)

## Datos y etiquetas de campo

### 2. Variables de campo disponibles
**Pregunta:** ¿Qué información se registró por árbol (altura, DAP, especie/familia, coordenadas, fotos, estado sanitario)?

**Respuesta:** Tienen datos georreferenciados de árboles individuales evaluados a campo, más de 120 árboles. Las etiquetas sobre imágenes están pendientes y se trabajarán con alumnos de la UNJu en el corto plazo.

---

### 4. Cobertura de etiquetas
**Pregunta:** ¿Porcentaje de árboles anotados por sitio? ¿Distribución por familia y por especie?

**Respuesta:** 
- Superficie de trabajo: **200-300 hectáreas** (reducido desde >1.000 ha originales)
- Aproximadamente **120+ árboles** con datos georreferenciados de campo
- Lista de especies: más de 20 categorías entre árboles y arbustos
- **Propuesta ajustada:** considerar solo árboles de gran porte → **≤6 categorías** para el alcance del trabajo

---

### 6. Cantidad de sitios
**Pregunta:** ¿Cuántos bosques/sitios diferentes hay? ¿Hay distintos tipos de bosque?

**Respuesta:** 
- Propuesta original involucraba muchos sitios con distintos tipos de bosque, composiciones de especies y planes de vuelo
- **Propuesta ajustada:** **1 solo sitio de 200-300 hectáreas**
- Esto reduce significativamente la variabilidad del problema

---

## Adquisición y calidad LiDAR/RGB

### 12. Calidad de datos RGB
**Pregunta:** ¿Qué resolución tienen las imágenes RGB? ¿Se usan para fotogrametría o solo apoyo visual?

**Respuesta:** Los datos LiDAR contienen atributos de **intensidad, RGB, y retornos múltiples**. (Pendiente: confirmar resolución específica y uso de ortomosaicos)

---

### 13. Datos multitemporales
**Pregunta:** ¿Existen datos multitemporales (mismas zonas en distintas fechas/épocas)?

**Respuesta:** No aplica. La propuesta ajustada considera **1 solo sitio**, por lo que no hay datos multitemporales disponibles para este trabajo.

---

## Preprocesamiento y segmentación actual

### 16. Herramientas actuales
**Pregunta:** ¿Qué software se usa (LiDR, CloudStation, PDAL, LAStools)? ¿Hay dependencias de licencias?

**Respuesta:** 
- Utilizan **LidR en R** para clasificación de suelo (algoritmo de clasificación ground/vegetation)
- Tienen los datos originales y pueden disponer de archivos en formato **.las 1.2 o 1.4**, o también **.laz**
- Tamaño por nube de puntos: **2-9 GB** (cada nube cubre ~30 ha)
- Acceso: pueden colgar los datos en la nube

---

## Riesgos y desconocidos sobre los datos

### 43. Completitud de los datos
**Pregunta:** ¿Todos los sitios tienen la misma calidad/completitud de información? ¿Hay datos faltantes?

**Respuesta:** No aplica a múltiples sitios. El trabajo se centrará en **1 solo sitio de 200-300 ha**, lo que simplifica el problema de completitud.

---

### 44. Variabilidad intersitio
**Pregunta:** ¿Hay diferencias marcadas en composición de especies, densidad de bosque, topografía entre sitios?

**Respuesta:** La propuesta original consideraba alta variabilidad entre sitios (distintos tipos de bosque, composiciones, planes de vuelo). La **propuesta ajustada con 1 solo sitio** implica **alta reducción de variabilidad**.

---

### 45. Temporalidad
**Pregunta:** ¿Los datos fueron tomados en diferentes años/estaciones? ¿Puede haber cambios en la estructura del bosque?

**Respuesta:** No aplica. Con **1 solo sitio** no hay variabilidad temporal entre adquisiciones.

---

## Resumen de cambios en el alcance del proyecto

### Alcance ORIGINAL (planificado inicialmente):
- Múltiples sitios/bosques diferentes
- >1.000 hectáreas
- Alta variabilidad (composición, densidad, topografía, planes de vuelo)
- 20+ categorías de especies/arbustos

### Alcance AJUSTADO (propuesta actual INTA):
- ✅ **1 solo sitio**
- ✅ **200-300 hectáreas**
- ✅ **≤6 categorías** (solo árboles de gran porte)
- ✅ **~120 árboles** con datos georreferenciados
- ✅ **Baja variabilidad** (1 tipo de bosque, 1 plan de vuelo)
- ⚠️ **Etiquetas en desarrollo**: datos de campo disponibles, etiquetas sobre imágenes pendientes (trabajo con UNJu)

---

## Acciones requeridas

### Crítico para avanzar:
1. **Acceder al taller grabado** con UNJu para entender estructura de datos
2. **Revisar muestras** de archivos LAS/LAZ y datos de campo
3. **Confirmar cronograma** de disponibilidad de etiquetas sobre imágenes
4. **Ajustar Sección 4 (Alcance)** del charter según el alcance reducido
5. **Revisar Sección 5 (Supuestos)** para validar contra nueva información

### Importante:
6. Confirmar formato exacto de datos de campo (CSV, shapefile, etc.)
7. Entender método de vinculación entre árboles de campo y nubes de puntos LiDAR
8. Definir estrategia de validación sin cross-site (solo 1 sitio disponible)

---

## Preguntas nuevas surgidas de las respuestas

1. **Etiquetas sobre imágenes**: ¿Qué cronograma tienen con UNJu? ¿Será parte del alcance de este trabajo o es actividad paralela?
2. **Formato de datos de campo**: ¿En qué formato están los 120+ árboles georreferenciados?
3. **Validación sin cross-site**: ¿Cómo validaremos generalización con 1 solo sitio? ¿Hold-out estándar? ¿K-fold espacial?
4. **Reducción de categorías**: ¿Cuáles son las 6 especies de árboles de gran porte que se considerarán?
5. **Taller UNJu**: ¿Cómo acceder a la grabación mencionada?
