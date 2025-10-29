# Plan de Proyecto (Agile)

Este folder contiene tu plan de proyecto basado en una estructura Agile. Los archivos viven en el repositorio principal (no en el submódulo) para que puedas versionar tus cambios aquí.

- Documento principal: `charter.tex`
- Figuras: `Figuras/`
- Artefactos de compilación de LaTeX están ignorados en `.gitignore` local.

## Compilación

Este plan usa la clase LaTeX `charter.cls` del submódulo `templates/Planificacion-AGILE` mediante una ruta relativa.

Requisitos sugeridos:
- TeX Live o MikTeX
- latexmk (opcional)

Comandos de ejemplo:
- pdflatex charter.tex (puede requerir 2-3 ejecuciones)
- latexmk -pdf charter.tex (si tenés latexmk)

Si LaTeX no encuentra la clase, verificá que el submódulo exista en `../templates/Planificacion-AGILE/charter.cls`.

## Estructura sugerida

El documento está inicializado con las secciones más comunes en un enfoque Agile:
- Product Backlog con épicas e historias de usuario
- Criterios de aceptación
- Fases de CRISP-DM (si aplica a IA/datos)
- Desglose técnico desde HU (WBS)
- Planificación de sprints y Gantt por sprints
- Gobernanza de datos y ética (si aplica)
- Gestión de riesgos
- Sprint Review y Sprint Retrospective

Modificá libremente el contenido. Este folder es tuyo y se versiona en `main`.
