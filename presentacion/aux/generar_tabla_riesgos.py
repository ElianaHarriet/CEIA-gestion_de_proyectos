import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import Rectangle
import numpy as np

# Configuración de figura con dark theme
fig, ax = plt.subplots(figsize=(16, 9), dpi=150)
fig.patch.set_facecolor('#0d1b0e')
ax.set_facecolor('#0d1b0e')

# Datos de riesgos (según charter.tex)
riesgos = [
    {
        'id': 'R1',
        'nombre': 'Datos insuficientes/\ndesbalanceados',
        'S': 8,
        'O': 4,
        'RPN': 32
    },
    {
        'id': 'R2',
        'nombre': 'Poder computacional\ninsuficiente',
        'S': 6,
        'O': 5,
        'RPN': 30
    },
    {
        'id': 'R3',
        'nombre': 'Reducción disponibilidad\nhoraria',
        'S': 7,
        'O': 7,
        'RPN': 49,
        'mitigacion': 'Planificación flexible (39h contingencia),\npriorización HU obligatorias, redacción distribuida',
        'S_post': 6,
        'O_post': 5,
        'RPN_post': 30
    },
    {
        'id': 'R4',
        'nombre': 'Calidad insuficiente\ndatos LiDAR',
        'S': 7,
        'O': 2,
        'RPN': 14
    },
    {
        'id': 'R5',
        'nombre': 'Software propietario\nno disponible',
        'S': 4,
        'O': 3,
        'RPN': 12
    },
    {
        'id': 'R6',
        'nombre': 'Demoras en feedback\nINTA/director',
        'S': 5,
        'O': 2,
        'RPN': 10
    },
    {
        'id': 'R7',
        'nombre': 'HU6 (RGB) sin valor\ndiscriminativo',
        'S': 4,
        'O': 5,
        'RPN': 20
    },
]

# Configurar colores según RPN
def get_severity_color(rpn):
    if rpn >= 30:
        return '#d32f2f', '#ffcdd2'  # Rojo oscuro, texto claro
    elif rpn >= 15:
        return '#ff8a65', '#1a1a1a'  # Naranja, texto oscuro
    else:
        return '#7cb342', '#1a1a1a'  # Verde, texto oscuro

# Ocultar ejes
ax.set_xlim(0, 10)
ax.set_ylim(0, len(riesgos) + 0.5)
ax.axis('off')

# Encabezados de columnas
headers = ['Riesgo', 'S', 'O', 'RPN', 'RPN*']
x_positions = [1.1, 4.9, 5.9, 6.9, 7.9]
widths = [3.6, 0.9, 0.9, 0.9, 0.9]

y_header = len(riesgos) + 0.1
for header, x_pos, width in zip(headers, x_positions, widths):
    # Fondo del encabezado
    rect = Rectangle((x_pos, y_header - 0.35), width, 0.5,
                     facecolor='#2d5f3d', edgecolor='#7cb342', linewidth=2)
    ax.add_patch(rect)
    
    # Texto del encabezado
    ax.text(x_pos + width/2, y_header - 0.1, header,
            ha='center', va='center', fontsize=20, fontweight='bold',
            color='#dcedc8', family='sans-serif')

# Dibujar filas
y_start = len(riesgos) - 0.5
for i, riesgo in enumerate(riesgos):
    y_pos = y_start - i
    
    # Color según RPN
    rpn_color, text_color = get_severity_color(riesgo['RPN'])
    
    # Columna: ID + Nombre del riesgo
    rect = Rectangle((x_positions[0], y_pos - 0.4), widths[0], 0.8,
                     facecolor='#1a3326', edgecolor='#4a7c59', linewidth=1.5)
    ax.add_patch(rect)
    
    # Texto con ID y nombre
    riesgo_texto = f"{riesgo['id']}: {riesgo['nombre']}"
    ax.text(x_positions[0] + widths[0]/2, y_pos, riesgo_texto,
            ha='center', va='center', fontsize=13, fontweight='normal',
            color='#dcedc8', family='sans-serif')
    
    # Columna: Severidad (S)
    rect = Rectangle((x_positions[1], y_pos - 0.4), widths[1], 0.8,
                     facecolor='#2d4a3d', edgecolor='#4a7c59', linewidth=1.5)
    ax.add_patch(rect)
    ax.text(x_positions[1] + widths[1]/2, y_pos, str(riesgo['S']),
            ha='center', va='center', fontsize=18, fontweight='bold',
            color='#9ccc65', family='sans-serif')
    
    # Columna: Ocurrencia (O)
    rect = Rectangle((x_positions[2], y_pos - 0.4), widths[2], 0.8,
                     facecolor='#2d4a3d', edgecolor='#4a7c59', linewidth=1.5)
    ax.add_patch(rect)
    ax.text(x_positions[2] + widths[2]/2, y_pos, str(riesgo['O']),
            ha='center', va='center', fontsize=18, fontweight='bold',
            color='#9ccc65', family='sans-serif')
    
    # Columna: RPN (con color según nivel)
    rect = Rectangle((x_positions[3], y_pos - 0.4), widths[3], 0.8,
                     facecolor=rpn_color, edgecolor='#000000', linewidth=2)
    ax.add_patch(rect)
    ax.text(x_positions[3] + widths[3]/2, y_pos, str(riesgo['RPN']),
            ha='center', va='center', fontsize=18, fontweight='bold',
            color=text_color, family='sans-serif')
    
    # Columna: RPN* (post-mitigación)
    if 'RPN_post' in riesgo:
        rpn_post_color, text_color_post = get_severity_color(riesgo['RPN_post'])
        rect = Rectangle((x_positions[4], y_pos - 0.4), widths[4], 0.8,
                         facecolor=rpn_post_color, edgecolor='#000000', linewidth=2)
        ax.add_patch(rect)
        ax.text(x_positions[4] + widths[4]/2, y_pos, str(riesgo['RPN_post']),
                ha='center', va='center', fontsize=18, fontweight='bold',
                color=text_color_post, family='sans-serif')
    else:
        rect = Rectangle((x_positions[4], y_pos - 0.4), widths[4], 0.8,
                         facecolor='#1a3326', edgecolor='#4a7c59', linewidth=1.5)
        ax.add_patch(rect)
        ax.text(x_positions[4] + widths[4]/2, y_pos, '--',
                ha='center', va='center', fontsize=18, fontweight='normal',
                color='#7cb342', family='sans-serif')
    
    # (Columna Mitigación eliminada)

# Leyenda de RPN
legend_y = -0.4
ax.text(1.5, legend_y, '●', fontsize=24, color='#d32f2f', ha='center')
ax.text(2.2, legend_y, 'Alta (≥30)', fontsize=13, color='#dcedc8', va='center')

ax.text(3.3, legend_y, '●', fontsize=24, color='#ff8a65', ha='center')
ax.text(4.1, legend_y, 'Media (15-29)', fontsize=13, color='#dcedc8', va='center')

ax.text(5.3, legend_y, '●', fontsize=24, color='#7cb342', ha='center')
ax.text(6.0, legend_y, 'Baja (<15)', fontsize=13, color='#dcedc8', va='center')

plt.tight_layout()
plt.savefig('/Users/elianah/code/CEIA/CEIA-gestion_de_proyectos/presentación/riesgos_tabla.png',
            dpi=150, bbox_inches='tight', facecolor='#0d1b0e', edgecolor='none')
print("✅ Tabla de gestión de riesgos generada: riesgos_tabla.png")
