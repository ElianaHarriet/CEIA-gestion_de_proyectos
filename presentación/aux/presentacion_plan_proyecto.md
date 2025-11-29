# Presentación del Plan de Proyecto

**Trabajo Final - Especialización en Inteligencia Artificial**

---

## Diapositiva 1: Carátula

**Aplicaciones de IA a la segmentación y clasificación de datos LIDAR para determinar especies en bosque nativo**

Carrera de Especialización en Inteligencia Artificial  
Facultad de Ingeniería - Universidad de Buenos Aires (FIUBA)

**Alumno:** Ing. Eliana Harriet  
**Director:** Ing. Martín Galarza - Ingeniero Forestal, INTA  
**Organización:** Instituto Nacional de Tecnología Agropecuaria (INTA)

Noviembre 2025

---

## Diapositiva 2: Introducción - Contexto

**Proyecto académico con aplicación real**

- Vinculación LSE (FIUBA) - INTA Yuto (Jujuy)
- Monitoreo de bosques nativos del NOA
- Tecnología LiDAR + fotogrametría con drones
- Más de 1000 hectáreas relevadas
- **Desafío:** automatizar clasificación de especies arbóreas

---

## Diapositiva 3: El Problema

**Limitaciones actuales:**

- Clasificación de especies es manual y costosa
- Procesos laboriosos y poco escalables
- Dificulta monitoreo frecuente a gran escala
- Datos críticos para gestión forestal y mercado de carbono

**Oportunidad:**

Gran volumen de datos LiDAR disponibles + técnicas de IA  
→ Automatización de segmentación y clasificación

---

## Diapositiva 4: Interesados

| Rol | Organización | Interés |
|-----|--------------|---------|
| **Auspiciantes** | FIUBA (LSE) / INTA | Recursos técnicos |
| **Cliente** | Equipo INTA Yuto | Herramienta para inventarios |
| **Impulsores** | Ing. Galarza / Ing. Speranza | Gestión y coordinación |
| **Responsable** | Ing. Eliana Harriet | Desarrollo del proyecto |
| **Usuario final** | Técnicos INTA Yuto | Uso operativo |

---

## Diapositiva 5: Propósito

**Dotar a INTA de una herramienta automatizada basada en IA**

Para:
- Clasificar especies arbóreas automáticamente
- Identificar cantidad de individuos por especie
- Monitorear bosques nativos de gran extensión

**Impacto esperado:**
- Más bosques monitoreados en menos tiempo
- Decisiones de gestión mejor fundamentadas
- Monitoreo continuo (semestral/anual)
- Tecnología escalable y transferible a otros sitios
- Habilita nuevas líneas de investigación en bosques nativos

---

## Diapositiva 6: Propuesta de Solución

**Pipeline integral basado en IA:**

1. Segmentación automática de árboles individuales
3. Extracción de variables estructurales
2. Clasificación de especies/familias por árbol

**Tecnologías:**
- Nubes de puntos LiDAR (formato .las/.laz)
- Python (PDAL, laspy, PyTorch/TensorFlow)
- Recursos GPU del LSE-FIUBA

---

## Diapositiva 7: Diagrama del Sistema

[Incluir imagen: diagBloques.png]

**Pipeline modular:**
- Adquisición → Preprocesamiento → Segmentación
- Extracción de features → Clasificación
- Validación → Entregables

---

## Diapositiva 8: Alcance

**INCLUYE:**

✅ Pipeline completo de procesamiento (modular y reproducible)  
✅ Segmentación de árboles individuales  
✅ Clasificación a nivel familia (objetivo: macro-F1 ≥ 0,70)  
✅ Clasificación a nivel especie (aspiracional: macro-F1 ≥ 0,60)  
✅ Extracción de variables estructurales  
✅ Validación espacial intra-sitio

**NO INCLUYE:**

❌ Adquisición de nuevos datos LiDAR  
❌ Desarrollo de aplicación web/móvil  
❌ Integración con sistemas de INTA  
❌ Clasificación de arbustos  
❌ Estimación directa de biomasa/carbono  
❌ Análisis multitemporal

---

## Diapositiva 9: Requerimientos Principales

**Épicas del Product Backlog:**

1. **Ingesta y preprocesamiento** (HU1-HU2)
   - Carga y validación de datos LiDAR
   - Normalización de alturas

2. **Segmentación** (HU3-HU4)
   - Detección de árboles individuales
   - Resumen de individuos por sitio

3. **Feature engineering** (HU5-HU6)
   - Variables estructurales (altura, copa, densidad)
   - Integración RGB (opcional)

4. **Clasificación** (HU7-HU8)
   - Familia (prioritario)
   - Especie (aspiracional)

---

## Diapositiva 10: Diagrama de Gantt

[Incluir imagen del Gantt con sprints]

**Metodología:** CRISP-DM + Scrum adaptado

- **12 sprints** de 2 semanas
- Duración: octubre 2025 - diciembre 2026
- **Hitos clave:**
  - Sprint 3: Segmentación funcional
  - Sprint 6: Clasificación familia
  - Sprint 9: Validación final
  - Sprint 12: Documentación y defensa

---

## Diapositiva 11: Gestión de Riesgos

| Riesgo | Probabilidad | Impacto | Severidad | Mitigación |
|--------|--------------|---------|-----------|------------|
| **Calidad de clasificación suelo/vegetación desconocida** | 4 | 6 | 24 | Validación visual iterativa, ajuste de parámetros |
| **Datos de campo insuficientes por categoría** | 3 | 5 | 15 | Análisis temprano, augmentación, priorizar clases |
| **Modelos no alcanzan métricas objetivo** | 3 | 5 | 15 | Múltiples modelos, balanceo de clases |
| **Retrasos en acceso a datos LiDAR** | 2 | 4 | 8 | Coordinación temprana con INTA |
| **Recursos computacionales insuficientes** | 2 | 4 | 8 | Acceso GPU LSE, optimización de código |

---

## Diapositiva 12: Gestión de Calidad

**Métricas de éxito acordadas:**

- **Familia:** macro-F1 ≥ 0,70
- **Especie:** macro-F1 ≥ 0,60 (aspiracional)
- **Segmentación:** tolerancia offset ± 0,10-0,20 m

**Validación:**
- Validación espacial intra-sitio (hold-out por bloques)
- Reproducibilidad total por script
- Documentación completa

**Entregables:**
- Pipeline documentado y ejecutable
- Nubes de puntos clasificadas
- Reportes de performance
- Base de datos con variables estructurales

---

## Diapositiva 13: Metodología CRISP-DM

**Fases del proyecto:**

1. **Comprensión del negocio:** Definición de los objetivos del proyecto junto a INTA y acuerdo en las métricas de éxito.
2. **Comprensión de datos:** Análisis exploratorio y evaluación de la calidad de los datos disponibles.
3. **Preparación:** Limpieza, normalización y segmentación de los datos para su posterior análisis.
4. **Modelado:** Desarrollo y validación de modelos para clasificar especies o familias de árboles.
5. **Evaluación:** Análisis de las métricas de desempeño, errores e interpretabilidad de los resultados.

*Fase 6 (Despliegue) fuera del alcance del trabajo final*

---

## Diapositiva 14: Cierre

**Proyecto innovador con impacto real:**

- Primera aplicación de IA para clasificación automatizada de especies en bosques nativos del NOA
- Colaboración directa FIUBA-INTA
- Pipeline abierto y reproducible
- Base para futuras líneas de investigación

**Próximos pasos:**
- Inicio: octubre 2025
- Defensa: diciembre 2026

**¡Gracias!**

---

*Presentación - Plan de Trabajo Final*  
*Especialización en Inteligencia Artificial - FIUBA*
