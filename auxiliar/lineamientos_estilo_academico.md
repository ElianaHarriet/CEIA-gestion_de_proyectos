# Lineamientos de Estilo Académico para el Trabajo Final

**Documento de referencia:** Compilación de correcciones aplicadas al charter del proyecto  
**Fecha de creación:** 10 de noviembre de 2025  
**Propósito:** Mantener consistencia en el estilo académico a lo largo de todo el documento

---

## 1. Gerundios

**Regla:** Evitar el uso de gerundios en la medida de lo posible.

### Estrategias de corrección:

#### a) Convertir a infinitivo
- ❌ "permitiendo la obtención de..."
- ✅ "que permiten la obtención de..."

#### b) Convertir a oraciones separadas
- ❌ "Los modelos generados a partir de estas técnicas representan la información mediante nubes de puntos, cuyo tamaño puede alcanzar o superar el orden de los gigabytes, debido a la alta densidad de datos."
- ✅ "Los modelos generados a partir de estas técnicas representan la información mediante nubes de puntos (archivos .las), cuyo tamaño puede alcanzar o superar el orden de los gigabytes, debido a la alta densidad de datos."

#### c) Usar construcciones alternativas
- ❌ "focalizándose en..."
- ✅ "con foco en..."
- ❌ "contribuyendo al monitoreo..."
- ✅ "contribuir al monitoreo..."

#### d) Usar cláusulas relativas
- ❌ "un pipeline integral, permitiendo generar..."
- ✅ "un pipeline integral que permite generar..."

---

## 2. Mayúsculas y minúsculas

### Después de dos puntos
**Regla:** Siempre usar minúscula después de dos puntos (excepto nombres propios).

**Ejemplos:**
- ❌ "se supone que: INTA garantizará..."
- ✅ "se supone que: INTA garantizará..." (OK porque INTA es nombre propio)
- ❌ "Propósito del proyecto: Dotar a INTA..."
- ✅ "Propósito del proyecto: dotar a INTA..."

### Siglas y acrónimos
**Regla:** IA siempre en mayúsculas (no "ia" ni "Ia").

---

## 3. Uso de cursivas (itálicas)

**Regla:** Términos en inglés y expresiones latinas van en cursiva.

**Ejemplos:**
- ✅ \textit{Light Detection and Ranging} (LiDAR)
- ✅ \textit{Cross-Industry Standard Process for Data Mining} (CRISP-DM)
- ✅ \textit{e.g.}, \textit{i.e.}
- ✅ \emph{Sprint Review}, \emph{Product Backlog}

**Excepción:** Cuando el término extranjero ya está ampliamente adoptado y no requiere énfasis (evaluar caso por caso).

---

## 4. Formato de números

### Separadores de miles
**Regla:** No usar puntos ni comas como separadores de miles en español académico. Usar espacio fino o nada.

**Ejemplos:**
- ❌ 1.000 hectáreas
- ✅ 1000 hectáreas
- ✅ 1\,000 hectáreas (con espacio fino en LaTeX, opcional)

### Rangos numéricos
**Regla:** Usar guion corto (--) en LaTeX para rangos.

**Ejemplos:**
- ✅ 200--300 ha
- ✅ 6--12 meses

---

## 5. Expresiones específicas

### "Con base en" vs "en base a"
**Regla:** Usar "con base en" (forma académica correcta).

**Ejemplos:**
- ❌ "en base a los datos disponibles"
- ✅ "con base en los datos disponibles"

### "A partir de"
**Regla:** Preferir "a partir de" para indicar origen o fundamento.

**Ejemplos:**
- ✅ "a partir de nubes de puntos LiDAR"
- ✅ "modelos generados a partir de estas técnicas"

---

## 6. Estructura de secciones en LaTeX

### Numeración automática
**Regla:** NO incluir números manualmente en los títulos de sección. LaTeX los numera automáticamente.

**Ejemplos:**
- ❌ `\section{1. Descripción técnica-conceptual del proyecto}`
- ✅ `\section{Descripción técnica-conceptual del proyecto}`

### Comando \titulo
**Regla:** El comando `\titulo` de la plantilla charter.cls solo debe usarse una vez en el preámbulo para definir el título del documento. NO usarlo dentro del contenido del documento.

**Uso correcto:**
```latex
% En el preámbulo:
\titulo{Aplicaciones de IA a la segmentación y clasificación de datos LIDAR...}

% Dentro del documento, usar \textbf para subtítulos:
\textbf{Funcionalidades opcionales} (se implementarán según...)
\textbf{Criterio para Story Points (SP).} Se puntúa cada historia...
```

---

## 7. Control de viudas y huérfanas

### Títulos huérfanos
**Regla:** Evitar que títulos importantes queden solos al final de una página.

**Solución aplicada:**
```latex
% En el preámbulo:
\usepackage{needspace}
\widowpenalty=10000
\clubpenalty=10000

% Antes de títulos importantes en el contenido:
\needspace{3\baselineskip}
\textbf{Riesgos identificados:}
```

**Cuándo aplicar `\needspace`:**
- Antes de subtítulos importantes dentro de secciones largas
- Especialmente antes de listas que siguen a un subtítulo
- En transiciones críticas del documento

---

## 8. Redacción académica general

### Objetividad y precisión
- Usar lenguaje preciso y técnico cuando corresponda
- Evitar ambigüedades
- Definir términos técnicos la primera vez que se usan

### Párrafos
- Mantener párrafos de longitud razonable (no más de 8-10 líneas)
- Un párrafo = una idea principal
- Usar conectores lógicos entre párrafos

### Voz activa vs pasiva
- Preferir voz activa cuando sea posible
- Voz pasiva aceptable en contextos técnicos específicos

---

## 9. Consistencia terminológica

### Términos clave del proyecto
Mantener consistencia en el uso de:
- **LiDAR** (no Lidar, ni LIDAR en algunos casos y LiDAR en otros)
- **INTA Yuto** (completo cuando se menciona por primera vez en una sección)
- **pipeline** (italizado o no, decidir y mantener consistencia)
- **nubes de puntos** (no "nube de punto")
- **árboles de gran porte** (término acordado con INTA)

### Unidades
- Siempre con espacio entre número y unidad: 200 ha, 120 árboles
- Usar abreviaturas estándar: ha (hectáreas), km (kilómetros)

---

## 10. Referencias y citas

### Formato de secciones internas
**Regla:** Usar referencias de LaTeX, no escribir números a mano.

**Ejemplo:**
- ✅ "como se detalla en la Sección~\ref{sec:gobernanza}"
- ❌ "como se detalla en la Sección 12"

---

## 11. Checklist de revisión

Antes de considerar una sección terminada, verificar:

- [ ] No hay gerundios innecesarios
- [ ] Todas las siglas están correctamente capitalizadas
- [ ] Términos en inglés están en cursiva
- [ ] Números sin separadores de miles incorrectos
- [ ] "Con base en" en lugar de "en base a"
- [ ] Minúsculas después de dos puntos (excepto nombres propios)
- [ ] Títulos de sección sin numeración manual
- [ ] No se usa `\titulo` dentro del contenido del documento
- [ ] Títulos importantes tienen `\needspace` si es necesario
- [ ] Terminología consistente en toda la sección
- [ ] Referencias internas usan `\ref`, no números manuales

---

## Notas adicionales

- Este documento debe actualizarse si se identifican nuevos patrones o reglas durante la redacción.
- En caso de duda sobre un estilo específico, documentar la decisión tomada aquí para mantener consistencia.
- Priorizar la claridad y precisión académica sobre el estilo literario.

---

**Última actualización:** 10 de noviembre de 2025
