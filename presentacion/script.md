# Guion para presentación: IA LIDAR Especies Bosque Nativo

> Tiempo total: 15 minutos (~1 min/diapo, ajustando según necesidad)
> Estilo: académico formal

--- (13 minutos, 14 segundos) ---

## 1. Portada (25 segundos)
- Buenas tardes, mi nombre es Eliana Harriet. Presento este trabajo final para la Carrera de Especialización en Inteligencia Artificial.
- El objetivo es desarrollar un modelo basado en inteligencia artificial para automatizar la segmentación de árboles individuales en nubes de puntos LiDAR y predecir sus respectivas especies, en colaboración con el Instituto Nacional de Tecnología Agropecuaria (INTA).

## 2. Introducción (54 segundos)
- Este trabajo se desarrolla en el marco de la Carrera de Especialización en Inteligencia Artificial de la FIUBA.
- Se trata de un proyecto académico con aplicación directa en un entorno operativo real, surgido del programa de vinculación del Laboratorio de Sistemas Embebidos (LSE) de FIUBA en colaboración con el Instituto Nacional de Tecnología Agropecuaria (INTA), más en particular con el equipo de Yuto, en Jujuy.
- El contexto se da en el monitoreo de bosques nativos del noroeste argentino, utilizando tecnología LiDAR y fotogrametría aérea con drones. Estas técnicas permiten la obtención de modelos tridimensionales de alta resolución espacial, facilitando la estimación de variables a nivel de árbol individual.
- A día de hoy ya hay algunos avances dado que desde 2021, el equipo técnico de INTA Yuto desarrolla estudios de monitoreo en Salta y Jujuy con imágenes RGB y sensores LiDAR, logrando datos de alta precisión en más de 1000 hectáreas de bosque nativo.

## 3. Problema (51 segundos)
- Actualmente, la obtención de información detallada sobre la composición de especies en bosques nativos es un proceso altamente manual, laborioso y costoso, lo que limita la frecuencia y la escala de los inventarios.
- Si bien existen algoritmos para segmentar árboles y extraer variables estructurales, persisten limitaciones importantes en la automatización de una clasificación precisa de especies arbóreas a nivel de árbol individual.
- La necesidad de contar con datos precisos y frecuentes es fundamental para la gestión forestal, el monitoreo de carbono y biodiversidad, y la toma de decisiones informadas.
- Ante el gran volumen de datos LiDAR disponibles, existe una oportunidad significativa de aplicar técnicas avanzadas de inteligencia artificial para automatizar la segmentación y clasificación de especies de manera escalable y reproducible.

## 4. Propósito (1 minuto, 14 segundos)
- El propósito central de este proyecto es dotar a INTA de una herramienta automatizada, basada en inteligencia artificial, que permita segmentar árboles individuales en nubes de puntos LiDAR y clasificar sus especies o familias, a partir de datos de campo y fotogrametría RGB.
- Esta solución busca transformar un proceso actualmente manual y costoso en una tarea reproducible, escalable y eficiente, habilitando el monitoreo de grandes extensiones de bosque nativo con mayor frecuencia y precisión.
- El desarrollo responde a la reciente incorporación de tecnología LiDAR en INTA Yuto, lo que abre la oportunidad de aplicar técnicas de IA que antes no eran viables y posiciona a la institución a la vanguardia en el uso de herramientas digitales para la gestión forestal.
- El valor diferencial radica en la construcción de un pipeline modular y abierto, adaptable a distintos escenarios y transferible a otros equipos y regiones, con impacto directo en la toma de decisiones, la gestión sostenible y la generación de conocimiento científico sobre los bosques nativos del noroeste argentino.
- En síntesis, el proyecto aspira a sentar las bases para la caracterización automatizada de especies arbóreas, optimizando recursos y contribuyendo a la conservación y manejo sostenible de los ecosistemas forestales.

## 5. Solución (1 minuto, 14 segundos)
- La solución consiste en el desarrollo de un pipeline integral basado en inteligencia artificial, diseñado para automatizar la segmentación de árboles individuales en nubes de puntos LiDAR y predecir categorías de especies, al menos a nivel de familia, con la aspiración de alcanzar clasificación a nivel de especie.
- El pipeline es modular, reproducible y escalable, e integra datos LiDAR, fotogrametría RGB y etiquetas de campo. Se estructura en etapas: adquisición y preprocesamiento de datos, segmentación de árboles, extracción de features, clasificación taxonómica, validación y generación de entregables.
- Se emplean técnicas de aprendizaje supervisado y no supervisado, combinando algoritmos de machine learning tradicionales y redes neuronales profundas especializadas en el procesamiento de nubes de puntos.
- El flujo principal abarca desde la adquisición de datos hasta la obtención de nubes de puntos clasificadas y bases de datos con información taxonómica y estructural, habilitando análisis de biomasa, monitoreo temporal y gestión forestal.
- El valor diferencial reside en la aplicación integral a bosques nativos del noroeste argentino, la colaboración directa con INTA como usuario final y la construcción de un pipeline abierto y documentado, que puede servir de base para futuros desarrollos en la región.

## 6. Diagrama del Sistema (51 segundos)
- El diagrama de bloques del sistema propuesto ilustra un pipeline modular que inicia con la adquisición de datos LiDAR y RGB, junto con etiquetas de campo.
- El flujo principal se compone de varias etapas: preprocesamiento de datos, segmentación de árboles individuales, extracción de features, clasificación taxonómica, validación y generación de entregables.
- Las líneas sólidas en el diagrama representan el camino crítico del sistema, mientras que las líneas punteadas indican ramificaciones opcionales, como análisis de biomasa o monitoreo temporal.
- El pipeline permite obtener nubes de puntos segmentadas por árbol, bases de datos con información taxonómica y estructural, y reportes de performance, todo bajo un enfoque reproducible y escalable.
- Esta arquitectura facilita la integración de nuevas fuentes de datos y la adaptación a distintos escenarios, asegurando la transferibilidad y el valor agregado para INTA y otros posibles usuarios.

## 7. Interesados (48 segundos)
- El proyecto involucra a una variedad de interesados clave:
    - **Cliente:** El equipo técnico de INTA Yuto, es destinatario principal de la herramienta, que la utilizará en actividades de investigación y monitoreo forestal.
    - **Impulsores:** Los Ingenieros Martín Galarza y Flavio Speranza, quienes aportan conocimiento experto y acompañan la definición de requerimientos y validaciones.
    - **Responsable:** Yo misma, como alumna de la FIUBA, a cargo del desarrollo y la integración del pipeline.
    - **Colaboradores:** Alumnos de la Universidad Nacional de Jujuy, que participan en tareas complementarias como la validación de datos.
- Cada uno de estos actores aporta una perspectiva y necesidades específicas, lo que enriquece el desarrollo y asegura la relevancia y aplicabilidad de la solución.

## 8. Alcance (54 segundos)
- El alcance del proyecto se concentra en un caso de estudio específico: un sitio forestal de 200 a 300 hectáreas, con 120 árboles georreferenciados y hasta seis categorías de árboles de gran tamaño. Este ajuste, respecto a la propuesta como fue planteada originalmente de múltiples sitios y más de 1000 hectáreas, permite un desarrollo más profundo y controlado del pipeline.
- Se incluye el desarrollo completo del pipeline de procesamiento: desde la carga y preprocesamiento de nubes de puntos LiDAR, integración de imágenes RGB y etiquetas de campo, hasta la generación de predicciones de especies y reportes de performance.
- El pipeline ha sido desarrollado específicamente para este proyecto y podrá ser extendido por INTA según necesidades futuras. Se prioriza la reproducibilidad, la modularidad y la documentación exhaustiva.
- Quedan fuera del alcance: la adquisición de nuevos datos, el desarrollo de aplicaciones web o móviles, la integración con sistemas de INTA y el análisis multitemporal (ya que solo se utiliza una campaña LiDAR).

## 9. Requerimientos (42 segundos)
Los requerimientos del proyecto son simples y concretos:
- Primero, el sistema debe poder cargar y validar los datos LiDAR y las etiquetas de campo, asegurando que todo esté correcto antes de procesar.
- Luego, se realiza el preprocesamiento y la segmentación automática de los árboles individuales en la nube de puntos.
- Por cada árbol, se extraen variables como altura, volumen y área de copa.
- El objetivo principal es clasificar cada árbol al menos a nivel de familia, y si los datos lo permiten, también a nivel de especie.
- Se prioriza que todo el proceso sea reproducible y documentado, y que los resultados sean claros y exportables para INTA.

## 10. Gestión de Calidad (45 segundos)
La gestión de calidad en este proyecto se basa en métricas objetivas y validaciones concretas en cada etapa del pipeline.
- Para la clasificación, el objetivo es alcanzar un macro-F1 de al menos 0,70 para familia y 0,60 para especie.
- En la segmentación, se exige que al menos el 90% del área esté correctamente segmentada y que el margen de error sea de unos 10 a 20 centímetros.
- Todos los resultados deben ser reproducibles y estar documentados, y la validación se realiza siempre dentro del mismo sitio de estudio.
- Además, los entregables deben ser claros y útiles para INTA, incluyendo reportes, bases de datos y visualizaciones.
- Por ejemplo, si la clasificación no alcanza el umbral acordado, se analiza el motivo y se ajustan los modelos o la calidad de los datos.

## 11. CRISP-DM (1 minuto, 7 segundos)
El proyecto sigue la metodología CRISP-DM, que estructura todo el proceso en cinco fases principales:
- Primero, la comprensión del negocio: aquí se define el problema, se identifican los objetivos y se acuerdan las métricas de éxito con INTA, como el macro-F1 y el margen de error aceptable.
- Luego, la comprensión de los datos: se analiza la calidad y cantidad de los datos LiDAR, RGB y etiquetas de campo, identificando posibles limitaciones y riesgos.
- En la preparación de los datos, se limpian y transforman los datos, se generan los modelos digitales y se vinculan las etiquetas de campo con los árboles en la nube de puntos.
- En la fase de modelado, se segmentan los árboles, se extraen variables y se entrenan los modelos de clasificación, siempre validando los resultados y ajustando según sea necesario.
- Finalmente, en la evaluación, se revisa si se alcanzan las métricas acordadas, se analizan los errores y se documentan los resultados para INTA.
Cada una de estas fases se adapta a los objetivos y recursos del proyecto, asegurando un enfoque ordenado, reproducible y alineado con las necesidades del equipo de INTA.

## 12. Diagrama de Gantt (51 segundos)
El cronograma del proyecto está organizado en 15 sprints, distribuidos a lo largo de 10 meses netos y totalizando unas 600 horas de trabajo.
Cada sprint tiene una duración de dos o tres semanas y está enfocado en una etapa clave del pipeline: desde la planificación y el análisis exploratorio, pasando por la ingesta y preprocesamiento de datos, la segmentación, la extracción de variables, la integración de RGB, la clasificación y la validación de resultados.
La secuencia de los sprints permite avanzar de manera ordenada y validar cada etapa antes de pasar a la siguiente. Por ejemplo, primero se asegura la calidad de los datos, luego se segmentan los árboles, después se extraen las variables y finalmente se entrenan y validan los modelos de clasificación.
Además, el cronograma contempla tiempo para reuniones con INTA, redacción de la memoria, preparación de la defensa y horas de contingencia para ajustes o imprevistos.

## 13. Gestión de Riesgos (1 minuto, 4 segundos)
- En este proyecto se identificaron varios riesgos clave que pueden afectar el cumplimiento de los objetivos y plazos.
- Entre los principales riesgos están: la insuficiencia o baja calidad de los datos LiDAR y de campo, limitaciones en la capacidad computacional para procesar grandes volúmenes de datos, y la posible reducción de la disponibilidad horaria por compromisos laborales o personales.
- También se consideran riesgos la dependencia de software específico, demoras en la retroalimentación por parte de INTA, y la incertidumbre sobre el valor agregado de integrar imágenes RGB al pipeline.
- Para mitigar estos riesgos, se prioriza especialmente la flexibilidad en la planificación y la capacidad de reorganizar tareas ante imprevistos, ya que la reducción de la disponibilidad horaria (R3) es el riesgo más relevante. Esto implica ajustar el cronograma y los entregables según la carga de trabajo real, manteniendo siempre una comunicación proactiva con los interesados y adaptando el pipeline a los recursos y resultados disponibles.
- Además, se establecen mecanismos de validación en cada etapa y se documentan las decisiones y cambios, permitiendo ajustar el enfoque ante imprevistos y asegurar la calidad de los entregables.

## 15. Cierre / Gracias (32 segundos)
- Para cerrar, este proyecto representa un avance concreto en la aplicación de inteligencia artificial al monitoreo y gestión de bosques nativos, integrando tecnología de vanguardia y colaboración interdisciplinaria.
- La solución desarrollada es escalable, transferible y está alineada con las necesidades reales de INTA, aportando valor tanto científico como operativo.
- Agradezco la atención y abro lugar para cualquier pregunta que haya surgido durante la presentación.
