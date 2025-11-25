import os
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
from jinja2 import Template

BASE_DIR = os.path.dirname(__file__)
DB_PATH = os.path.join(BASE_DIR, 'responses.db')
OUT_DIR = os.path.join(BASE_DIR, 'output')
os.makedirs(OUT_DIR, exist_ok=True)

def read_db():
    if not os.path.exists(DB_PATH):
        raise FileNotFoundError(f"Base de datos no encontrada en {DB_PATH}. Ejecuta la app o crea la tabla 'responses'.")
    con = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query('SELECT * FROM responses', con, parse_dates=['created_at'])
    con.close()
    return df

def save_table(df, name):
    path = os.path.join(OUT_DIR, f'{name}.csv')
    df.to_csv(path, index=False, encoding='utf-8')
    return path

def plot_counts(series, title, filename, kind='bar', figsize=(8,5)):
    plt.figure(figsize=figsize)
    if kind == 'pie':
        series.plot.pie(autopct='%1.1f%%')
    else:
        series.plot(kind='bar')
    plt.title(title)
    plt.tight_layout()
    outpath = os.path.join(OUT_DIR, filename)
    plt.savefig(outpath)
    plt.close()
    return outpath

def explode_comma_column(df, colname):
    # handle NaN and empty strings
    s = df[colname].fillna('').astype(str)
    s = s[s != '']
    exploded = s.str.split(',').explode().str.strip()
    exploded = exploded[exploded != '']
    return exploded

def generate_report(df):
    report_items = []

    # Variables categóricas a resumir
    categorical = ['age_range','gender','career','type_ia','freq_3months','docente_competence','apoyo_pref','conocimiento_responsable','revisar_criticamente','mejora_comprension']
    for col in categorical:
        if col in df.columns:
            counts = df[col].value_counts(dropna=True)
            csv_path = save_table(counts.reset_index().rename(columns={col:'category', col:col}), f'counts_{col}')
            img = plot_counts(counts, f'Distribución: {col}', f'chart_{col}.png')
            report_items.append({'title': col, 'csv': os.path.basename(csv_path), 'img': os.path.basename(img), 'table_html': counts.to_frame().to_html()})

    # Horas por semana (numérica)
    if 'hours_per_week' in df.columns:
        h = pd.to_numeric(df['hours_per_week'], errors='coerce').fillna(0)
        desc = h.describe()
        save_table(desc.reset_index().rename(columns={0:'value'}), 'hours_description')
        # histogram
        plt.figure(figsize=(8,5))
        h.plot.hist(bins=20)
        plt.title('Histograma: horas por semana')
        plt.tight_layout()
        histpath = os.path.join(OUT_DIR, 'hist_hours.png')
        plt.savefig(histpath)
        plt.close()
        report_items.append({'title':'hours_per_week','csv':'hours_description.csv','img':os.path.basename(histpath),'table_html':desc.to_frame().to_html()})

    # Ventajas (multi-valor)
    if 'ventajas' in df.columns:
        v = explode_comma_column(df, 'ventajas')
        if not v.empty:
            vc = v.value_counts()
            save_table(vc.reset_index().rename(columns={'index':'ventaja',0:'count'}), 'ventajas_counts')
            imgv = plot_counts(vc, 'Ventajas (frecuencia)', 'chart_ventajas.png')
            report_items.append({'title':'ventajas','csv':'ventajas_counts.csv','img':os.path.basename(imgv),'table_html':vc.to_frame().to_html()})

    # Riesgos (multi-valor)
    if 'riesgos' in df.columns:
        r = explode_comma_column(df, 'riesgos')
        if not r.empty:
            rc = r.value_counts()
            save_table(rc.reset_index().rename(columns={'index':'riesgo',0:'count'}), 'riesgos_counts')
            imgr = plot_counts(rc, 'Riesgos (frecuencia)', 'chart_riesgos.png')
            report_items.append({'title':'riesgos','csv':'riesgos_counts.csv','img':os.path.basename(imgr),'table_html':rc.to_frame().to_html()})

    # Guardar datos totales
    save_table(df, 'responses_full')

    # Generar HTML simple usando template
    template = Template('''
<!doctype html>
<html lang="es">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Informe Encuesta IA - UPDS Cochabamba</title>
    <style>
        :root{--bg:#f7f7f7;--card:#ffffff;--accent:#2b7cff}
        body{font-family:Segoe UI, Roboto, Arial, sans-serif;background:var(--bg);margin:0;padding:18px}
        header{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
        h1{margin:0;font-size:1.3rem}
        .toolbar{margin-left:auto}
        .btn{background:var(--accent);color:#fff;padding:8px 12px;border-radius:6px;border:none;cursor:pointer}
        .container{max-width:1100px;margin:16px auto}
        section{background:var(--card);padding:14px;border-radius:8px;box-shadow:0 1px 6px rgba(0,0,0,0.06);margin-bottom:14px}
        section h2{margin:0 0 8px 0;font-size:1.05rem}
        .flex{display:flex;flex-direction:column;gap:12px}
        .media{display:flex;flex-direction:column;gap:8px}
        img{max-width:100%;height:auto;border-radius:6px}
        table.dataframe{width:100%;border-collapse:collapse}
        table.dataframe th, table.dataframe td{padding:6px;border:1px solid #ddd;text-align:left}
        @media(min-width:900px){.media{flex-direction:row}.media img{width:48%}.media div.table-wrap{width:52%;overflow:auto}}
        @media print{.btn{display:none} section{page-break-inside:avoid}}
    </style>
    <script>
        function saveAsPDF(){ window.print(); }
    </script>
</head>
<body>
    <div class="container">
        <header>
            <h1>Informe - Encuesta uso de IA (resumen)</h1>
            <div class="toolbar">
                <button class="btn" onclick="saveAsPDF()">Guardar/Exportar como PDF</button>
            </div>
        </header>
        <p style="color:#555;margin-top:8px">Fecha de generación: {{ now }}</p>
{% for item in items %}
    <section>
        <h2>{{ loop.index }}. {{ item.title }}</h2>
        <div class="media">
            <img src="{{ item.img }}" alt="{{ item.title }}">
            <div class="table-wrap">{{ item.table_html | safe }}</div>
        </div>
        <p style="margin-top:10px">CSV: <a href="{{ item.csv }}">{{ item.csv }}</a></p>
    </section>
{% endfor %}
    <section>
        <h2>Datos completos</h2>
        <p>Descargar dataset completo: <a href="responses_full.csv">responses_full.csv</a></p>
    </section>
    </div>
</body>
</html>
''')

    html = template.render(items=report_items, now=pd.Timestamp.utcnow())
    html_path = os.path.join(OUT_DIR, 'report.html')
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(html)
    print('Informe generado en:', html_path)

def main():
    print('Leyendo base de datos...')
    df = read_db()
    print(f'Registros leídos: {len(df)}')
    generate_report(df)

    # Intentar generar PDF si se solicita vía variable de entorno o argumento CLI
    try:
        import argparse
        parser = argparse.ArgumentParser(add_help=False)
        parser.add_argument('--pdf', action='store_true', help='Generar PDF del informe (requiere wkhtmltopdf)')
        parser.add_argument('--wkpath', type=str, default=None, help='Ruta al ejecutable wkhtmltopdf (opcional)')
        args, _ = parser.parse_known_args()
    except Exception:
        args = None

    if args and args.pdf:
        html_path = os.path.join(OUT_DIR, 'report.html')
        pdf_path = os.path.join(OUT_DIR, 'report.pdf')
        try:
            import pdfkit
            config = None
            if args.wkpath:
                config = pdfkit.configuration(wkhtmltopdf=args.wkpath)
            elif os.getenv('WKHTMLTOPDF_PATH'):
                config = pdfkit.configuration(wkhtmltopdf=os.getenv('WKHTMLTOPDF_PATH'))

            options = {
                'enable-local-file-access': None,
                'quiet': ''
            }
            print('Generando PDF (wkhtmltopdf)...')
            pdfkit.from_file(html_path, pdf_path, options=options, configuration=config)
            print('PDF generado en:', pdf_path)
        except Exception as e:
            print('No se pudo generar PDF automáticamente. Error:', e)
            print('Asegúrate de instalar wkhtmltopdf y la librería python-pdfkit. Alternativamente, abre report.html y usa "Guardar como PDF" desde el navegador.')

if __name__ == '__main__':
    main()
