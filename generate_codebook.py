import os
import csv
import argparse
from collections import defaultdict

ROOT = os.path.dirname(__file__)
DB_OUT = os.path.join(ROOT, 'output')
CODEBOOK_CSV = os.path.join(DB_OUT, 'codebook.csv')
CODEBOOK_HTML = os.path.join(DB_OUT, 'codebook.html')

def collect_from_seeds(n=1000):
    # import seeds.generate_one dynamically
    import seeds
    vals = defaultdict(set)
    for _ in range(n):
        r = seeds.generate_one()
        for k, v in r.items():
            if v is None:
                continue
            # multi items stored as comma-separated
            if k in ('ventajas', 'riesgos') and isinstance(v, str):
                parts = [p.strip() for p in v.split(',') if p.strip()]
                for p in parts:
                    vals[k].add(p)
            else:
                vals[k].add(str(v))
    # convert sets to sorted lists
    return {k: sorted(list(v)) for k, v in vals.items()}

def build_rows(collected):
    # mapping of variable to conceptual/operational/instrument (based on tabla_variables.md)
    mapping = {
        'age_range': ('Edad','Rango de edad en categorías (18-19,20-24,25-29,30-34,35+)','Encuesta (pregunta 1)'),
        'gender': ('Género','Categorías: F / M / Otro','Encuesta (pregunta 2)'),
        'career': ('Carrera','Texto categorizado (lista de carreras + otros)','Encuesta (pregunta 3)'),
        'semester': ('Semestre','Semestre cursado (1..8+)','Encuesta (pregunta 4)'),
        'type_ia': ('Tipo de IA usada','Opciones: Solo texto / Especializada / No para tareas técnicas / Ninguna','Encuesta (pregunta 5)'),
        'freq_3months': ('Frecuencia de uso (3 meses)','Categorías: No uso / 1 vez mes / 2-3 veces mes / 1-2 sem / 3+ sem','Encuesta (pregunta 6)'),
        'hours_per_week': ('Horas por semana','Número entero: horas/semana','Encuesta (pregunta 7)'),
        'docente_competence': ('Competencia docente','Categorías: No integra / Tolerado sin guía / Usa como apoyo / Enseña uso responsable','Encuesta (pregunta 8)'),
        'apoyo_pref': ('Apoyo preferido','Opciones: Acompañamiento docente / Uso de IA / Combinación / No requiere / Otros','Encuesta (pregunta 9)'),
        'conocimiento_responsable': ('Conocimiento responsable','Categorías: Nulo / Básico / Intermedio / Avanzado','Encuesta (pregunta 10)'),
        'revisar_criticamente': ('Revisión crítica','Categorías: Nunca / A veces / Casi siempre / Siempre y contrasto','Encuesta (pregunta 11)'),
        'mejora_comprension': ('Mejora de comprensión','Categorías: No ha mejorado / Ligera / Bastante / Mucho','Encuesta (pregunta 12)'),
        'ventajas': ('Ventajas (multi)','Ítems múltiples (Ahorro tiempo, Acceso rápido, Organización, Práctica, Mejora calidad, Adaptación digital, Mejora perfil, Otros)','Encuesta (pregunta 13)'),
        'riesgos': ('Riesgos / Dificultades (multi)','Ítems múltiples (Errores info, Dependencia, Dificultad para aplicar, Falta de orientación, Pensamiento crítico, Adaptación, Otros)','Encuesta (pregunta 14)'),
        'created_at': ('Fecha de respuesta','Timestamp (UTC)','Base de datos / app (created_at)')
    }

    rows = []
    for var, meta in mapping.items():
        observed = collected.get(var, [])
        observed_display = ', '.join(observed[:20])
        if len(observed) > 20:
            observed_display += ', ...'
        rows.append({
            'variable': meta[0],
            'concepto': meta[0],
            'operacional': meta[1],
            'indicadores': observed_display if observed else '',
            'instrumento': meta[2]
        })
    return rows

def write_csv(rows):
    os.makedirs(DB_OUT, exist_ok=True)
    with open(CODEBOOK_CSV, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['variable','concepto','operacional','indicadores','instrumento'])
        writer.writeheader()
        for r in rows:
            writer.writerow(r)

def write_html(rows):
    os.makedirs(DB_OUT, exist_ok=True)
    with open(CODEBOOK_HTML, 'w', encoding='utf-8') as f:
        f.write('<!doctype html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n')
        f.write('<meta name="viewport" content="width=device-width,initial-scale=1">\n')
        f.write('<style>body{font-family:Segoe UI,Roboto,Arial,sans-serif;margin:10px}table{width:100%;border-collapse:collapse}th,td{padding:8px;border:1px solid #ddd;text-align:left}thead th{background:#f3f6fb}@media(max-width:800px){table,thead,tbody,tr,th,td{display:block}thead{display:none}tr{margin-bottom:10px}td{border:none;padding:6px 0}td:before{content:attr(data-label);font-weight:600;display:inline-block;width:130px}} </style>\n')
        f.write('<title>Codebook</title>\n</head>\n<body>\n')
        f.write('<h2>Codebook / Tabla de variables (generada desde seeds)</h2>\n')
        f.write('<table>\n<thead><tr><th>Variable</th><th>Definición operacional</th><th>Indicadores (ejemplos)</th><th>Instrumento</th></tr></thead>\n<tbody>\n')
        for r in rows:
            f.write('<tr>')
            f.write(f'<td data-label="Variable">{r["variable"]}</td>')
            f.write(f'<td data-label="Operacional">{r["operacional"]}</td>')
            f.write(f'<td data-label="Indicadores">{r["indicadores"]}</td>')
            f.write(f'<td data-label="Instrumento">{r["instrumento"]}</td>')
            f.write('</tr>\n')
        f.write('</tbody>\n</table>\n')
        f.write('<p style="color:#666;font-size:0.9rem;margin-top:8px">Generado por <code>generate_codebook.py</code> a partir de muestras sintéticas de <code>seeds.generate_one()</code>.</p>\n')
        f.write('</body>\n</html>')

def main():
    parser = argparse.ArgumentParser(description='Genera codebook a partir de seeds.py')
    parser.add_argument('--samples', type=int, default=1000, help='Número de registros sintéticos a muestrear (por defecto 1000)')
    args = parser.parse_args()

    collected = collect_from_seeds(args.samples)
    rows = build_rows(collected)
    write_csv(rows)
    write_html(rows)
    print('Codebook generado:', CODEBOOK_CSV, CODEBOOK_HTML)

if __name__ == '__main__':
    main()
