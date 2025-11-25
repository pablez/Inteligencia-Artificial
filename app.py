from flask import Flask, render_template, request, redirect, send_file, Response
import sqlite3
import os
from datetime import datetime
import io
import csv

DB_PATH = os.path.join(os.path.dirname(__file__), 'responses.db')

def init_db():
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    cur.execute('''
    CREATE TABLE IF NOT EXISTS responses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        age_range TEXT,
        gender TEXT,
        career TEXT,
        semester TEXT,
        type_ia TEXT,
        freq_3months TEXT,
        hours_per_week INTEGER,
        docente_competence TEXT,
        apoyo_pref TEXT,
        conocimiento_responsable TEXT,
        revisar_criticamente TEXT,
        mejora_comprension TEXT,
        ventajas TEXT,
        riesgos TEXT,
        created_at TEXT
    )
    ''')
    con.commit()
    con.close()

app = Flask(__name__)

# Inicializa la base de datos al importar/arrancar la aplicación
init_db()

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    # Recolectar campos del formulario
    age_range = request.form.get('age_range')
    gender = request.form.get('gender')
    career = request.form.get('career')
    semester = request.form.get('semester')
    type_ia = request.form.get('type_ia')
    freq_3months = request.form.get('freq_3months')
    hours_per_week = request.form.get('hours_per_week')
    docente_competence = request.form.get('docente_competence')
    apoyo_pref = request.form.get('apoyo_pref')
    conocimiento_responsable = request.form.get('conocimiento_responsable')
    revisar_criticamente = request.form.get('revisar_criticamente')
    mejora_comprension = request.form.get('mejora_comprension')

    ventajas_list = request.form.getlist('ventajas') or []
    ventajas_otros = request.form.get('ventajas_otros', '').strip()
    if ventajas_otros:
        ventajas_list.append(ventajas_otros)
    ventajas = ','.join(ventajas_list)

    riesgos_list = request.form.getlist('riesgos') or []
    riesgos_otros = request.form.get('riesgos_otros', '').strip()
    if riesgos_otros:
        riesgos_list.append(riesgos_otros)
    riesgos = ','.join(riesgos_list)

    created_at = datetime.utcnow().isoformat()

    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    cur.execute('''INSERT INTO responses
        (age_range,gender,career,semester,type_ia,freq_3months,hours_per_week,docente_competence,apoyo_pref,conocimiento_responsable,revisar_criticamente,mejora_comprension,ventajas,riesgos,created_at)
        VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
    ''', (
        age_range, gender, career, semester, type_ia, freq_3months, hours_per_week or 0,
        docente_competence, apoyo_pref, conocimiento_responsable, revisar_criticamente, mejora_comprension, ventajas, riesgos, created_at
    ))
    con.commit()
    con.close()

    return redirect('/thanks')

@app.route('/thanks')
def thanks():
    return render_template('thanks.html')

@app.route('/export')
def export_csv():
    # Export DB content as CSV
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    cur.execute('SELECT * FROM responses')
    rows = cur.fetchall()
    headers = [d[0] for d in cur.description]
    con.close()

    si = io.StringIO()
    cw = csv.writer(si)
    cw.writerow(headers)
    cw.writerows(rows)
    output = si.getvalue()
    mem = io.BytesIO()
    mem.write(output.encode('utf-8'))
    mem.seek(0)
    filename = f'responses_{datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")}.csv'
    return send_file(mem, mimetype='text/csv', download_name=filename, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
