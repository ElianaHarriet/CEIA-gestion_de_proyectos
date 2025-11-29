import matplotlib
matplotlib.use('Agg')  # Backend sin interfaz gráfica
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from datetime import datetime, timedelta
import numpy as np

# Configuración de figura de alta resolución con dark theme
fig, ax = plt.subplots(figsize=(16, 9), dpi=150)
fig.patch.set_facecolor('#0d1b0e')  # Verde muy oscuro casi negro
ax.set_facecolor("#070a07")  # Asegurar que el área del plot también sea oscura

# Definir sprints y fechas con paleta verde-natural desaturada en el centro
sprints = [
    ('Sprint 0\nPlan', '2025-10-21', '2025-12-09', '#7cb342'),
    ('Sprint 1-2\nEDA + Prep', '2026-01-05', '2026-02-01', '#9ccc65'),
    ('Sprint 3-4\nSegmentación', '2026-03-30', '2026-05-10', '#8ba888'),  # Desaturado
    ('Sprint 5-6\nFeatures', '2026-05-11', '2026-06-20', '#9db59a'),      # Desaturado
    ('Sprint 7-8\nClasificación\nFamilia', '2026-06-22', '2026-07-25', '#a8c4a5'),  # Desaturado
    ('Sprint 9-10\nClasificación\nEspecie', '2026-08-03', '2026-09-12', '#8bc34a'),
    ('Sprint 11\nValidación', '2026-09-14', '2026-10-10', '#689f38'),
    ('Sprint 12-14\nDoc + Defensa', '2026-10-12', '2026-12-12', '#558b2f'),
]

# Hitos importantes con estilo actualizado
hitos = [
    ('Plan completo', '2025-12-09', 0.5),
    ('Segmentación OK', '2026-05-10', 2.5),
    ('Clasificación familia', '2026-07-25', 4.5),
    ('Validación final', '2026-10-10', 6.5),
    ('Defensa pública', '2026-12-12', 7.5),
]

# Convertir fechas
def parse_date(date_str):
    return datetime.strptime(date_str, '%Y-%m-%d')

# Fecha de inicio del proyecto
project_start = parse_date('2025-10-21')

# Dibujar barras de sprints con sombra
y_pos = 0
for sprint_name, start, end, color in sprints:
    start_date = parse_date(start)
    end_date = parse_date(end)
    duration = (end_date - start_date).days
    start_offset = (start_date - project_start).days
    
    # Sombra
    ax.barh(y_pos, duration, left=start_offset, height=0.65, 
            color='#000000', alpha=0.2, zorder=1)
    
    # Barra principal
    ax.barh(y_pos, duration, left=start_offset, height=0.6, 
            color=color, edgecolor='#2d5f3d', linewidth=2,
            label=sprint_name, zorder=2)
    
    # Etiqueta del sprint
    ax.text(start_offset + duration/2, y_pos, sprint_name, 
            ha='center', va='center', fontsize=12, fontweight='bold',
            color='#0d1b0e', family='sans-serif')  # Texto oscuro en barras claras
    
    y_pos += 1

# Dibujar hitos con estilo mejorado
for hito_name, hito_date, hito_y in hitos:
    hito_dt = parse_date(hito_date)
    hito_offset = (hito_dt - project_start).days
    
    # Marcador de hito
    ax.plot(hito_offset, hito_y, marker='D', markersize=14, 
            color='#c6ff00', markeredgecolor='#558b2f', 
            markeredgewidth=2.5, zorder=10)
    
    # Etiqueta del hito
    ax.annotate(hito_name, xy=(hito_offset, hito_y), 
                xytext=(15, 0), textcoords='offset points',
                fontsize=11, fontweight='bold', color='#dcedc8',
                bbox=dict(boxstyle='round,pad=0.4', 
                         facecolor='#1a3326', edgecolor='#7cb342', linewidth=2))

# Configurar ejes
ax.set_ylim(-0.5, len(sprints) - 0.5)
# El proyecto termina el 12 de dic 2026, mostramos hasta Q1 2027 para contexto
ax.set_xlim(0, 450)

# Etiquetas temporales (trimestres) con estilo claro
quarters = [
    (0, 'Q4\n2025'),
    (70, 'Q1\n2026'),
    (161, 'Q2\n2026'),
    (252, 'Q3\n2026'),
    (343, 'Q4\n2026'),
    (434, 'Q1\n2027'),
]

ax.set_xticks([q[0] for q in quarters])
ax.set_xticklabels([q[1] for q in quarters], fontsize=13, fontweight='bold', 
                    color='#aed581', family='sans-serif')

ax.set_yticks([])
ax.set_xlabel('Cronograma del Proyecto', fontsize=15, fontweight='bold', 
              labelpad=15, color='#aed581', family='sans-serif')

# Grid vertical para trimestres con líneas sutiles
for q_pos, _ in quarters:
    ax.axvline(x=q_pos, color='#2d5f3d', linestyle='--', linewidth=1.5, alpha=0.4)

# Título con estilo de la presentación
ax.set_title('Diagrama de Gantt\nAplicaciones de IA a la segmentación y clasificación de datos LiDAR',
             fontsize=17, fontweight='bold', pad=25, color='#dcedc8', 
             family='sans-serif')

# Invertir eje Y para que Sprint 0 esté arriba
ax.invert_yaxis()

# Leyenda de hitos con estilo actualizado
hito_marker = mpatches.Patch(facecolor='#c6ff00', label='Hitos clave', 
                             edgecolor='#558b2f', linewidth=2)
ax.legend(handles=[hito_marker], loc='upper right', fontsize=12, 
          framealpha=0.9, facecolor='#1a3326', edgecolor='#7cb342', 
          labelcolor='#dcedc8')

# Quitar bordes y ajustar color de ejes
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_visible(False)
ax.spines['bottom'].set_color('#2d5f3d')
ax.tick_params(axis='x', colors='#aed581')

plt.tight_layout()
plt.savefig('/Users/elianah/code/CEIA/CEIA-gestion_de_proyectos/presentación/gantt_simplificado.png', 
            dpi=150, bbox_inches='tight', facecolor='#0d1b0e', edgecolor='none')
print("✅ Gantt simplificado generado con dark theme: gantt_simplificado.png")
