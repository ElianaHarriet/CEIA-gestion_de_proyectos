# Preguntas para INTA - Semana 1 (Noviembre 2025)

## 1. Datos y etiquetas de campo

### Estado actual y disponibilidad de etiquetas
- ¿Las etiquetas de especies a nivel de árbol individual ya están disponibles o están en proceso de validación? 
- ¿Cuál es el cronograma estimado de disponibilidad?
- **Justificación**: En Sección 5 (Supuestos) asumí que "están en validación, con confirmación temprana requerida". Necesito confirmar esto para validar la viabilidad del proyecto.

### Superficie y cobertura
- ¿Cuántas hectáreas tienen etiquetas de especie/familia a nivel árbol individual? 
- ¿En qué proporción respecto al total de datos LiDAR adquiridos (>1.000 ha)?
- **Justificación**: Necesito dimensionar correctamente el dataset de entrenamiento/validación.

### Composición taxonómica
- ¿Cuántas categorías de especies/familias hay en el dataset? 
- ¿Existe un desbalance marcado (especies dominantes vs. raras)?
- **Justificación**: Necesito esta información para dimensionar el problema de clasificación y evaluar estrategias para clases desbalanceadas.

### Calidad y confiabilidad de las etiquetas
- ¿Hay inconsistencias o dudas en la identificación botánica? 
- ¿Quién hizo la clasificación (botánico, técnico de campo)? 
- ¿Qué nivel de confianza tienen en las etiquetas?
- **Justificación**: La calidad de las etiquetas impacta directamente en la viabilidad del proyecto y el nivel de precisión alcanzable.

---

## 2. Datos LiDAR: estructura y acceso

### Estructura de archivos LAS
- ¿Qué versión de LAS están usando? 
- ¿Los archivos están clasificados (ground/vegetation) o son nubes crudas?
- ¿Qué campos y atributos contienen (intensidad, RGB, retornos múltiples, etc.)?
- ¿Hay documentación disponible sobre la estructura?
- **Justificación**: Toda la propuesta técnica depende de poder procesar estos datos correctamente. Necesito entender la estructura para planificar el pipeline de preprocesamiento.

### Almacenamiento y acceso
- ¿Dónde están alojados los datos (servidor INTA, nube, disco local)? 
- ¿Cuál es el tamaño total del dataset?
- ¿Cómo será el acceso durante el proyecto (descarga, acceso remoto, VPN)?
- **Justificación**: Necesito planificar el entorno de trabajo y estimar tiempos de transferencia/procesamiento.

---

## 3. Caracterización de sitios

### Distribución espacial
- ¿Cuántos bosques/sitios diferentes hay en el dataset? 
- ¿Cuántas hectáreas por bosque? 
- ¿Hay diferencias notables entre sitios (composición de especies, densidad, topografía)?
- **Justificación**: En Sección 4 (Alcance) mencioné "validación en múltiples sitios". Necesito saber cuántos sitios independientes tengo para diseñar la estrategia de validación cross-site.

---

## 4. Referencias bibliográficas

### Wang y colaboradores (2024)
- Buscar referencia bibliográfica completa mencionada en la propuesta.
- ¿Qué técnicas específicas proponen para segmentación/clasificación de árboles con LiDAR?
- **Nota**: Investigar por mi cuenta antes de la reunión.

---

## Resumen de prioridades para la reunión

### 🔴 CRÍTICO (validar viabilidad del proyecto):
1. Estado actual de las etiquetas y cronograma de disponibilidad
2. Superficie real con etiquetas disponibles
3. Cantidad de especies/familias en el dataset
4. Estructura de archivos LAS y documentación

### 🟡 IMPORTANTE (refinar planificación):
5. Calidad y confiabilidad de las etiquetas
6. Cantidad de sitios independientes para validación
7. Acceso y almacenamiento de datos

### Objetivos de la reunión:
- ✅ Confirmar acceso continuo a los datos durante todo el proyecto
- ✅ Validar supuestos de la Sección 5 del charter
- ✅ Ajustar alcance de la Sección 4 si es necesario según las respuestas
